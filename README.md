# Appointment Management for a Medical Practice (Parts I & II)

Django 5.2 LTS · Python 3.12

## I. Project setup (commands used)

```bash
python3.12 -m venv env
source env/bin/activate            # Windows: env\Scripts\activate
pip install -r requirements.txt    # Django>=5.2,<5.3

django-admin startproject gestion_des_rendez_vous
cd gestion_des_rendez_vous
python manage.py startapp Practice       # User, Specialty, Doctor, Patient
python manage.py startapp Appointments   # Appointment
```

## II. Generating the database

1. Models: `Practice/models.py` and `Appointments/models.py`.
2. `settings.py`:
   - `INSTALLED_APPS` += `"Practice"`, `"Appointments"`
   - `AUTH_USER_MODEL = "Practice.User"`
   - `MEDIA_URL = "/media/"`, `MEDIA_ROOT = BASE_DIR / "media"`
   - Database file named after the class: **rename `MyClass.sqlite3` to your class name**
3. `python manage.py makemigrations Practice Appointments`
4. `python manage.py migrate`

Optional: `python manage.py createsuperuser` then `python manage.py runserver`
and open `/admin/` (all models are registered).

## Design notes

- **User** inherits `AbstractUser` and is set as `AUTH_USER_MODEL`. Doctor and Patient
  inherit from this `User` (multi-table inheritance). Once a custom user model exists,
  `django.contrib.auth.models.User` is swapped out and can't be subclassed, so the custom
  User is the "predefined User" the subject means.
- **Doctor**: `license_number` is the PK (`max_length=6` + `MinLengthValidator(6)`).
  **Patient**: `national_id` is the PK (`RegexValidator(r'^\d{8}$')`). Django keeps `user_ptr` automatically.
- A single `phone_validator` (`^\d{8}$`) is declared once and reused by both models.
- `birth_date` is checked by a validator (`< today`).
- **Specialty** has `specialty_name`; `Doctor.specialties` is a plain `ManyToManyField` (no through).
- **Appointment**: `reason` TextField; `prescription` optional FileField
  (`upload_to='prescriptions/'`, `.pdf` only); `status` via `TextChoices`, default Pending;
  `duration_minutes` default 30; `created_at` / `updated_at` automatic; FKs
  `'Practice.Doctor'` and `'Practice.Patient'`.
- `Meta`: `ordering = ['appointment_date']` + `UniqueConstraint(doctor, appointment_date)`.
- `clean()` requires `appointment_date > timezone.now()` only on creation or when the date
  changes, so a past appointment can still be confirmed/cancelled or get its prescription.
  It is deliberately not a `CheckConstraint` (a DB constraint can't depend on the current time).
- Validators and `clean()` run through ModelForms/admin/`full_clean()`, not `save()`.
