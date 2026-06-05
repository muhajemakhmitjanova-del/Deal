from rest_framework import serializers
from main.models import Branch, Process, Deal
from django.contrib.auth import get_user_model

User = get_user_model()


class BranchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Branch
        fields = ['id', 'name', 'address']


class ProcessSerializer(serializers.ModelSerializer):
    branch = BranchSerializer(read_only=True)
    branch_id = serializers.PrimaryKeyRelatedField(
        queryset=Branch.objects.all(), source='branch', write_only=True
    )

    class Meta:
        model = Process
        fields = ['id', 'name', 'branch', 'branch_id']


class DealSerializer(serializers.ModelSerializer):
    process = ProcessSerializer(read_only=True)
    process_id = serializers.PrimaryKeyRelatedField(
        queryset=Process.objects.all(), source='process', write_only=True
    )
    client = serializers.StringRelatedField(read_only=True)
    client_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), source='client', write_only=True
    )

    class Meta:
        model = Deal
        fields = ['id', 'title', 'amount', 'created_at', 'process', 'process_id', 'client', 'client_id']
        read_only_fields = ['created_at']