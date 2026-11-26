from django.contrib import admin

from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('appointment_date', 'doctor', 'patient', 'status', 'duration_minutes')
    list_filter = ('status', 'doctor')
    search_fields = ('reason', 'doctor__last_name', 'patient__last_name', 'patient__national_id')
    autocomplete_fields = ('doctor', 'patient')   # search boxes instead of drop-down lists
    date_hierarchy = 'appointment_date'