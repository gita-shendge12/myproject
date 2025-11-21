from django.urls import path
from . import views

urlpatterns = [
    path("", views.add_appointment, name="add_appointment"),
    path("appointments/", views.appointment_list, name="appointment_list"),
    path("approve/<int:id>/", views.approve, name="approve"),
]
