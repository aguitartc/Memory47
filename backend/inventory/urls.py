from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ItemViewSet, MovementHistoryViewSet

router = DefaultRouter()
router.register(r'items', ItemViewSet, basename='item')
router.register(r'movements', MovementHistoryViewSet, basename='movement')

urlpatterns = [
    path('', include(router.urls)),
]
