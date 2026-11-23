from datetime import date

from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator, RegexValidator
from django.db import models


# Single phone validator declared once and reused by Doctor and Patient
# (8-digit Tunisian format).
phone_validator = RegexValidator(
    regex=r'^\d{8}$',
    message="The phone number must contain exactly 8 digits.",
)


def validate_birth_date(value):
    """birth_date must be earlier than today."""
    if value >= date.today():
        raise ValidationError("The birth date must be earlier than today.")


class User(AbstractUser):
    """Custom user model (AUTH_USER_MODEL = 'Practice.User').

    Inherits id, username, password, email, first_name, last_name
    from AbstractUser.
    """

    def __str__(self):
        return self.get_full_name() or self.username


class Specialty(models.Model):
    specialty_name = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name_plural = "specialties"
        ordering = ['specialty_name']

    def __str__(self):
        return self.specialty_name


class Doctor(User):
    # Multi-table inheritance: Django keeps the user_ptr link to User
    # automatically; license_number becomes the primary key.
    license_number = models.CharField(
        max_length=6,
        primary_key=True,
        validators=[MinLengthValidator(6)],
    )
    phone = models.CharField(max_length=8, validators=[phone_validator])
    # Classic many-to-many, no intermediate (through) class.
    specialties = models.ManyToManyField(Specialty, related_name='doctors')

    class Meta:
        verbose_name = "doctor"
        verbose_name_plural = "doctors"

    def __str__(self):
        return f"Dr {self.first_name} {self.last_name} ({self.license_number})"


class Patient(User):
    national_id = models.CharField(
        max_length=8,
        primary_key=True,
        validators=[RegexValidator(r'^\d{8}$', "The national ID must contain exactly 8 digits.")],
    )
    phone = models.CharField(max_length=8, validators=[phone_validator])
    birth_date = models.DateField(validators=[validate_birth_date])

    class Meta:
        verbose_name = "patient"
        verbose_name_plural = "patients"

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.national_id})"
