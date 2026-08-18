from django.urls import path
from .views import QRResolveView

urlpatterns = [
    path('resolve/<str:qr_code>/', QRResolveView.as_view(), name='qr-resolve'),
]
