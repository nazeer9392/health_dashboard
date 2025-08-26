from django.shortcuts import render
from .models import NavLink,HealthStatus,Appointment
# Create your views here.
def dashboard(request):
    navlinks = NavLink.objects.all()
    healthstatus = HealthStatus.objects.all()
    upcoming_appointments = Appointment.objects.all()
    #group appoinment by day
    appointments_by_day = {}
    for appointment in upcoming_appointments:
        if appointment.day not in appointments_by_day:
            appointments_by_day[appointment.day] = []
            appointments_by_day[appointment.day].append(appointment)

    context={
        'navlinks':navlinks,
        'healthstatus':healthstatus,
        'appointments_by_day':appointments_by_day
    }
    context['days_list'] = list(range(1, 32))
    return render(request,'dashboard/dashboard.html',context)
def calendar_view(request):
    days = list(range(1, 32))
    return render(request, 'dashboard/calendar_view.html',{'days':days})
