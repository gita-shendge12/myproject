from django.shortcuts import render, redirect
from .models import Appointment
from django.utils.dateparse import parse_datetime

def add_appointment(request):
    if request.method == 'POST':
        Appointment.objects.create(
            name=request.POST.get("name"),
            mobile=request.POST.get("mobile"),
            address=request.POST.get("address"),
            datetime=parse_datetime(request.POST.get("datetime")),
        )
        return render(request, "success.html")
    return render(request, "add_appointment.html")


def appointment_list(request):
    data = Appointment.objects.all().order_by('-id')
    return render(request, "appointment_list.html", {"appointments": data})


def approve(request, id):
    a = Appointment.objects.get(id=id)
    a.status = "Approved"
    a.save()
    return redirect("appointment_list")
