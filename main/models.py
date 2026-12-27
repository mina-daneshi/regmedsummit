from django.db import models
from django.core.validators import FileExtensionValidator

AUDIENCE_CAPACITY = 30


class AudienceRegistration(models.Model):

    full_name = models.CharField(max_length=255)
    field = models.CharField(max_length=255)
    university_degree = models.CharField(max_length=255)
    student_number = models.CharField(max_length=50)
    national_id = models.CharField(max_length=10)
    student_card = models.FileField(
        upload_to='student_cards/',
        validators=[FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png', 'webp'])],
    )
    telegram_id = models.CharField(max_length=100, blank=True)
    entry_year = models.CharField(max_length=4)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.full_name} - {self.student_number}'


class Reservation(models.Model):

    full_name = models.CharField()
    phone_number = models.CharField()
    field = models.CharField()
    degree = models.CharField()
    document = models.FileField(
        upload_to='.',
        null=True,
        validators=[FileExtensionValidator(allowed_extensions=[ 'pdf', 'odf', 'tex', 'doc', 'docx' ])]
        )
    