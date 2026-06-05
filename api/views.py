
# Create your views here.
from django.shortcuts import render
from rest_framework.generics import ListAPIView, RetrieveAPIView, CreateAPIView, UpdateAPIView, DestroyAPIView
from rest_framework.permissions import IsAuthenticated
from main.models import Branch, Process, Deal
from .serializers import BranchSerializer, ProcessSerializer, DealSerializer



class BranchListView(ListAPIView):
    serializer_class = BranchSerializer
    permission_classes = [IsAuthenticated]
    queryset = Branch.objects.all()


class BranchDetailView(RetrieveAPIView):
    serializer_class = BranchSerializer
    permission_classes = [IsAuthenticated]
    queryset = Branch.objects.all()


class BranchCreateView(CreateAPIView):
    serializer_class = BranchSerializer
    permission_classes = [IsAuthenticated]
    queryset = Branch.objects.all()


class BranchUpdateView(UpdateAPIView):
    serializer_class = BranchSerializer
    permission_classes = [IsAuthenticated]
    queryset = Branch.objects.all()


class BranchDeleteView(DestroyAPIView):
    serializer_class = BranchSerializer
    permission_classes = [IsAuthenticated]
    queryset = Branch.objects.all()



class ProcessListView(ListAPIView):
    serializer_class = ProcessSerializer
    permission_classes = [IsAuthenticated]
    queryset = Process.objects.all()


class ProcessDetailView(RetrieveAPIView):
    serializer_class = ProcessSerializer
    permission_classes = [IsAuthenticated]
    queryset = Process.objects.all()


class ProcessCreateView(CreateAPIView):
    serializer_class = ProcessSerializer
    permission_classes = [IsAuthenticated]
    queryset = Process.objects.all()


class ProcessUpdateView(UpdateAPIView):
    serializer_class = ProcessSerializer
    permission_classes = [IsAuthenticated]
    queryset = Process.objects.all()


class ProcessDeleteView(DestroyAPIView):
    serializer_class = ProcessSerializer
    permission_classes = [IsAuthenticated]
    queryset = Process.objects.all()



class DealListView(ListAPIView):
    serializer_class = DealSerializer
    permission_classes = [IsAuthenticated]
    queryset = Deal.objects.all()


class DealDetailView(RetrieveAPIView):
    serializer_class = DealSerializer
    permission_classes = [IsAuthenticated]
    queryset = Deal.objects.all()


class DealCreateView(CreateAPIView):
    serializer_class = DealSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(client=self.request.user)


class DealUpdateView(UpdateAPIView):
    serializer_class = DealSerializer
    permission_classes = [IsAuthenticated]
    queryset = Deal.objects.all()


class DealDeleteView(DestroyAPIView):
    serializer_class = DealSerializer
    permission_classes = [IsAuthenticated]
    queryset = Deal.objects.all()