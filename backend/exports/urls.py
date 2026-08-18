from django.urls import path
from .views import ExportCSVView, ExportICSView

urlpatterns = [
    path('csv/', ExportCSVView.as_view(), name='export-csv'),
    path('ics/', ExportICSView.as_view(), name='export-ics'),
]
