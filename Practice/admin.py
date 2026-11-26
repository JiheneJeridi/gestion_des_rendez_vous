from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.forms import UserChangeForm, UserCreationForm

from .models import Doctor, Patient, Specialty, User


# ---------- Forms: Django's user forms hash the password ----------

class DoctorCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Doctor
        fields = ('username', 'license_number', 'first_name', 'last_name',
                  'email', 'phone', 'specialties')


class DoctorChangeForm(UserChangeForm):
    class Meta(UserChangeForm.Meta):
        model = Doctor
        fields = '__all__'


class PatientCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Patient
        fields = ('username', 'national_id', 'first_name', 'last_name',
                  'email', 'phone', 'birth_date')


class PatientChangeForm(UserChangeForm):
    class Meta(UserChangeForm.Meta):
        model = Patient
        fields = '__all__'


# ---------- Admin classes ----------

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    """Default Django user admin: password hashed, 'change password' link."""


@admin.register(Doctor)
class DoctorAdmin(UserAdmin):
    form = DoctorChangeForm
    add_form = DoctorCreationForm
    list_display = ('license_number', 'first_name', 'last_name', 'phone', 'email')
    search_fields = ('license_number', 'username', 'first_name', 'last_name')
    ordering = ('last_name',)
    filter_horizontal = ('specialties',)
    list_filter = ('specialties',)

    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Doctor', {'fields': ('license_number', 'phone', 'specialties')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'email')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'password1', 'password2',
                       'license_number', 'first_name', 'last_name',
                       'email', 'phone', 'specialties'),
        }),
    )

    def get_readonly_fields(self, request, obj=None):
        # The primary key must not change after creation.
        return ('license_number',) if obj else ()


@admin.register(Patient)
class PatientAdmin(UserAdmin):
    form = PatientChangeForm
    add_form = PatientCreationForm
    list_display = ('national_id', 'first_name', 'last_name', 'phone', 'birth_date')
    search_fields = ('national_id', 'username', 'first_name', 'last_name')
    ordering = ('last_name',)
    list_filter = ()
    filter_horizontal = ()

    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Patient', {'fields': ('national_id', 'phone', 'birth_date')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'email')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'password1', 'password2',
                       'national_id', 'first_name', 'last_name',
                       'email', 'phone', 'birth_date'),
        }),
    )

    def get_readonly_fields(self, request, obj=None):
        # The primary key must not change after creation.
        return ('national_id',) if obj else ()


admin.site.register(Specialty)
