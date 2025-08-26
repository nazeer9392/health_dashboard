from django.core.management.base import BaseCommand
from dashboard.models import NavLink, HealthStatus, Appointment

class Command(BaseCommand):
    help = 'Populates the database with sample data'

    def handle(self, *args, **options):
        # Navigation Links
        nav_links = [
            {'name': 'Dashboard', 'icon': 'grid'},
            {'name': 'History', 'icon': 'clock'},
            {'name': 'Calendar', 'icon': 'calendar'},
            {'name': 'Appointments', 'icon': 'clipboard'},
            {'name': 'Statistics', 'icon': 'pie-chart'},
            {'name': 'Tests', 'icon': 'activity'},
            {'name': 'Chat', 'icon': 'chat'},
            {'name': 'Support', 'icon': 'question-circle'},
            {'name': 'Setting', 'icon': 'gear'},
        ]
        for link in nav_links:
            NavLink.objects.get_or_create(**link)
        
        # Health Status
        health_status = [
            {'name': 'Healthy Heart', 'status': 'good', 'date': 'Oct 12, 2021'},
            {'name': 'Lungs', 'status': 'bad', 'date': 'Oct 12, 2021'},
            {'name': 'Teeth', 'status': 'good', 'date': 'Oct 12, 2021'},
            {'name': 'Bone', 'status': 'good', 'date': 'Oct 12, 2021'},
        ]
        for status in health_status:
            HealthStatus.objects.get_or_create(**status)
        
        # Appointments
        appointments = [
            {'day': 'Thursday', 'title': 'Health checkup complete', 'time': '09:00 AM', 'type': 'general'},
            {'day': 'Thursday', 'title': 'Ophthalmologist', 'time': '11:00 AM', 'type': 'eye'},
            {'day': 'Saturday', 'title': 'Cardiologist', 'time': '01:00 PM', 'type': 'heart'},
            {'day': 'Saturday', 'title': 'Neurologist', 'time': '03:00 PM', 'type': 'brain'},
        ]

        for appointment in appointments:
            Appointment.objects.get_or_create(**appointment)
        
        self.stdout.write(self.style.SUCCESS('Successfully populated sample data'))
