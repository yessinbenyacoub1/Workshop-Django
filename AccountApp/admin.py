from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from AppointmentApp.admin import AppointmentInline
from .models import Doctor, Patient, Specialty, User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Informations personnelles", {
            "fields": ("first_name", "last_name", "email"),
        }),
    )


@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('username', 'license_number')
    search_fields = ('phone', 'license_number')
    list_filter = ('username',)
    ordering = ('license_number',)

    fieldsets = (
        ("Compte", {
            "fields": ("username", "first_name", "last_name", "email"),
        }),
        ("Médecin", {
            "fields": ("license_number", "phone"),
        }),
    )

    def get_readonly_fields(self, request, obj=None):
        if obj:
            return ('license_number',)
        return ()


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('national_id', 'last_name', 'first_name', 'phone', 'birth_date')
    search_fields = ('national_id', 'last_name', 'first_name', 'phone')

    fieldsets = (
        ("Compte", {
            "fields": ("username", "first_name", "last_name", "email"),
        }),
        ("Patient", {
            "fields": ("national_id", "phone", "birth_date"),
        }),
    )

    inlines = [AppointmentInline]

    def get_readonly_fields(self, request, obj=None):
        if obj:
            return ('national_id',)
        return ()