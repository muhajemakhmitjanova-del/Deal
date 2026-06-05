from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .serializers import *
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.authtoken.models import Token
from rest_framework import status, generics
from users.models import User, PasswordResetOTP
from rest_framework.generics import RetrieveUpdateAPIView, GenericAPIView
from rest_framework.views import APIView
from django.utils import timezone
from datetime import timedelta
from users.utils import generate_otp, send_otp_email


class RegisterAPIView(GenericAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({"message": "Пользователь успешно создан!"}, status=status.HTTP_201_CREATED)


@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
    serializer = LoginSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    return Response(serializer.validated_data)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request):
    Token.objects.filter(user=request.user).delete()
    return Response({"message": "Токен успешно удалён, пользователь разлогинен!"})


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_account(request):
    user = request.user
    Token.objects.filter(user=user).delete()
    user.delete()
    return Response({"message": "Аккаунт успешно удалён!"}, status=status.HTTP_204_NO_CONTENT)


class ProfileAPIView(RetrieveUpdateAPIView):
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]
    queryset = User.objects.all()

    def get_object(self):
        return self.request.user


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def change_password(request):
    serializer = ChangePasswordSerializer(data=request.data, context={'request': request})
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response({"message": "Пароль успешно изменён!"}, status=status.HTTP_200_OK)


class RequestOTPview(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RequestOTPSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email']

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({"error": "Пользователь не найден"}, status=status.HTTP_404_NOT_FOUND)

        PasswordResetOTP.objects.filter(user=user, is_used=False).update(is_used=True)

        otp = generate_otp(4)
        PasswordResetOTP.objects.create(user=user, otp=otp)
        send_otp_email(email, otp)

        return Response({"message": "OTP отправлен. Действителен 5 минут"}, status=status.HTTP_200_OK)


class VerifyOTPView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = VerifyOTPSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email']
        otp = serializer.validated_data['otp']

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({"error": "Пользователь не найден"}, status=status.HTTP_404_NOT_FOUND)

        otp_obj = PasswordResetOTP.objects.filter(
            user=user, otp=otp, is_used=False
        ).last()

        if not otp_obj:
            return Response({"error": "Неверный OTP"}, status=status.HTTP_400_BAD_REQUEST)

        return Response({"message": "OTP подтвержден"}, status=status.HTTP_200_OK)


class ResetPasswordView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = ResetPasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email']
        otp = serializer.validated_data['otp']
        new_password = serializer.validated_data['new_password']

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({"error": "Пользователь не найден"}, status=status.HTTP_404_NOT_FOUND)

        otp_obj = PasswordResetOTP.objects.filter(
            user=user, otp=otp, is_used=False
        ).last()

        if not otp_obj:
            return Response({"error": "Неверный OTP"}, status=status.HTTP_400_BAD_REQUEST)

        user.set_password(new_password)
        user.save()

        otp_obj.is_used = True
        otp_obj.save()

        return Response({"message": "Пароль успешно обновлен"}, status=status.HTTP_200_OK)


class RequestRegisterAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RequestRegisterOTPSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email']

        PasswordResetOTP.objects.filter(
            email=email, is_used=False, purpose='register'
        ).update(is_used=True)

        otp = generate_otp(4)
        PasswordResetOTP.objects.create(email=email, otp=otp, purpose='register')
        send_otp_email(email, otp)

        return Response(
            {"message": "OTP для регистрации отправлен. Действителен 5 минут."},
            status=status.HTTP_200_OK
        )


class VerifyRegisterAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        email = request.data.get('email')
        otp = request.data.get('otp')

        if not email or not otp:
            return Response({"error": "Email и OTP обязательны"}, status=status.HTTP_400_BAD_REQUEST)

        otp_obj = PasswordResetOTP.objects.filter(
            email=email, otp=otp, is_used=False, purpose='register'
        ).first()

        if not otp_obj:
            return Response({"error": "Неверный OTP"}, status=status.HTTP_400_BAD_REQUEST)

        if otp_obj.created_at < timezone.now() - timedelta(minutes=5):
            return Response({"error": "OTP истёк"}, status=status.HTTP_400_BAD_REQUEST)

        otp_obj.is_used = True
        otp_obj.save()

        return Response({"message": "OTP подтвержден"}, status=status.HTTP_200_OK)


class RegisterCompleteAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        email = request.data.get('email')
        otp = request.data.get('otp')
        password = request.data.get('password')

        if not email or not otp or not password:
            return Response({"error": "Все поля обязательны"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            otp_obj = PasswordResetOTP.objects.get(
                email=email, otp=otp, is_used=False, purpose='register'
            )
        except PasswordResetOTP.DoesNotExist:
            return Response({"error": "Неверный OTP"}, status=status.HTTP_400_BAD_REQUEST)

        if User.objects.filter(email=email).exists():
            return Response({"error": "Пользователь уже существует"}, status=status.HTTP_400_BAD_REQUEST)

        user = User.objects.create_user(email=email, password=password)

        otp_obj.is_used = True
        otp_obj.save()

        return Response({"message": "Регистрация завершена"}, status=status.HTTP_201_CREATED)