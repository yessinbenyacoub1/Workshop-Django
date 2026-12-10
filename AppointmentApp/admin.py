from django.contrib import admin, messages

from .models import Appointment


class AppointmentInline(admin.StackedInline):
    model = Appointment
    fk_name = "patient"
    extra = 0
    fields = ("doctor", "appointment_date", "duration_minutes", "status", "reason", "prescription")
    ordering = ("-appointment_date",)


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'appointment_date', 'status')
    list_filter = ('status',)
    search_fields = ('patient__phone', 'patient__last_name', 'doctor__last_name')
    ordering = ('appointment_date',)

    readonly_fields = ('created_at', 'updated_at')

    fieldsets = (
        ("Rendez-vous", {
            "fields": ("doctor", "patient", "appointment_date", "duration_minutes", "status"),
        }),
        ("Consultation", {
            "fields": ("reason", "prescription"),
        }),
        ("Suivi", {
            "fields": ("created_at", "updated_at"),
        }),
    )

    actions = ['confirm_appointments', 'cancel_appointments']

    @admin.action(description="Confirmer les rendez-vous sélectionnés")
    def confirm_appointments(self, request, queryset):
        updated = queryset.update(status=Appointment.Status.CONFIRMED)
        self.message_user(
            request,
            f"{updated} rendez-vous confirmé(s).",
            messages.SUCCESS,
        )

    @admin.action(description="Annuler les rendez-vous sélectionnés")
    def cancel_appointments(self, request, queryset):
        updated = queryset.update(status=Appointment.Status.CANCELLED)
        self.message_user(
            request,
            f"{updated} rendez-vous annulé(s).",
            messages.WARNING,
        )