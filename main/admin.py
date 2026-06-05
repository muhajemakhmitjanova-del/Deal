from django.contrib import admin
from django.contrib import admin
from .models import Branch, Process, Deal

# Register your models here.

@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'address']
    search_fields = ['name', 'address']


@admin.register(Process)
class ProcessAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'branch']
    search_fields = ['name']
    list_filter = ['branch']


@admin.register(Deal)
class DealAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'amount', 'created_at', 'process', 'client']
    search_fields = ['title', 'client__email']
    list_filter = ['process', 'created_at']



