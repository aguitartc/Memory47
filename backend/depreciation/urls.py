from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DepreciationRuleViewSet

router = DefaultRouter()
router.register(r'rules', DepreciationRuleViewSet, basename='depreciation-rule')

urlpatterns = [
    path('', include(router.urls)),
]
