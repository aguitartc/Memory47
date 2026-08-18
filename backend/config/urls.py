from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/', include('backend.core.urls')),
    path('api/v1/accounts/', include('backend.accounts.urls')),
    path('api/v1/workspaces/', include('backend.workspaces.urls')),
    path('api/v1/locations/', include('backend.locations.urls')),
    path('api/v1/inventory/', include('backend.inventory.urls')),
    path('api/v1/events/', include('backend.events.urls')),
    path('api/v1/attachments/', include('backend.attachments.urls')),
    path('api/v1/qr/', include('backend.qr_codes.urls')),
    path('api/v1/depreciation/', include('backend.depreciation.urls')),
    path('api/v1/search/', include('backend.search.urls')),
    path('api/v1/exports/', include('backend.exports.urls')),
    path('api/v1/audit/', include('backend.audit.urls')),
]
