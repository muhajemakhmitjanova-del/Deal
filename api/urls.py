from django.urls import path,include
from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()

urlpatterns = [
    path('',include('api.yasg')),
    path('', include(router.urls)),
    path("auth/", include("api.auth.urls")),
    
    path('branches/', BranchListView.as_view(), name='branch-list'),
    path('branches/<int:pk>/', BranchDetailView.as_view(), name='branch-detail'),
    path('branches/create/', BranchCreateView.as_view(), name='branch-create'),
    path('branches/<int:pk>/update/', BranchUpdateView.as_view(), name='branch-update'),
    path('branches/<int:pk>/delete/', BranchDeleteView.as_view(), name='branch-delete'),
    path('processes/', ProcessListView.as_view(), name='process-list'),
    path('processes/<int:pk>/', ProcessDetailView.as_view(), name='process-detail'),
    path('processes/create/', ProcessCreateView.as_view(), name='process-create'),
    path('processes/<int:pk>/update/', ProcessUpdateView.as_view(), name='process-update'),
    path('processes/<int:pk>/delete/', ProcessDeleteView.as_view(), name='process-delete'),
    path('deals/', DealListView.as_view(), name='deal-list'),
    path('deals/<int:pk>/', DealDetailView.as_view(), name='deal-detail'),
    path('deals/create/', DealCreateView.as_view(), name='deal-create'),
    path('deals/<int:pk>/update/', DealUpdateView.as_view(), name='deal-update'),
    path('deals/<int:pk>/delete/', DealDeleteView.as_view(), name='deal-delete'),
]