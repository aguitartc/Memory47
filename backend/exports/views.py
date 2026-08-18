import csv
from django.http import HttpResponse
from rest_framework import views, permissions
from backend.inventory.models import Item
from backend.events.models import Event


class ExportCSVView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        workspace_id = request.query_params.get('workspace')
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="inventory_export.csv"'

        writer = csv.writer(response)
        writer.writerow(['ID', 'Name', 'Code', 'Category', 'Status', 'Purchase Price', 'Currency'])

        items = Item.objects.all()
        if workspace_id:
            items = items.filter(workspace_id=workspace_id)

        for item in items:
            writer.writerow([str(item.id), item.name, item.code, item.category, item.status, item.purchase_price, item.currency])

        return response


class ExportICSView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        workspace_id = request.query_params.get('workspace')
        response = HttpResponse(content_type='text/calendar')
        response['Content-Disposition'] = 'attachment; filename="events_export.ics"'

        events = Event.objects.all()
        if workspace_id:
            events = events.filter(workspace_id=workspace_id)

        ics_lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Memory47//Events Calendar//ES"]

        for event in events:
            dtstart = event.timestamp.strftime('%Y%m%dT%H%M%SZ')
            ics_lines.extend([
                "BEGIN:VEVENT",
                f"UID:{event.id}@memory47.local",
                f"DTSTAMP:{dtstart}",
                f"DTSTART:{dtstart}",
                f"SUMMARY:{event.get_event_type_display()} - {event.description or 'Evento'}",
                f"DESCRIPTION:{event.description or ''}",
                "END:VEVENT"
            ])

        ics_lines.append("END:VCALENDAR")
        response.content = "\r\n".join(ics_lines)
        return response
