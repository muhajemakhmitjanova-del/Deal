from django.urls import path
from .views import *

urlpatterns = [
    path('', main_page, name='main_page'),
    path('branch/<int:pk>/', branch_detail, name='branch_detail'),
    path('add-branch/', add_branch, name='add_branch'),
    path('change-branch/<int:pk>/', change_branch, name='change_branch'),
    path('delete-branch/<int:pk>/', delete_branch, name='delete_branch'),
    path('process/<int:pk>/', process_detail, name='process_detail'),
    path('add-process/', add_process, name='add_process'),
    path('change-process/<int:pk>/', change_process, name='change_process'),
    path('delete-process/<int:pk>/', delete_process, name='delete_process'),
    path('deal/<int:pk>/', deal_detail, name='deal_detail'),
    path('add-deal/', add_deal, name='add_deal'),
    path('change-deal/<int:pk>/', change_deal, name='change_deal'),
    path('delete-deal/<int:pk>/', delete_deal, name='delete_deal'),
]