from django.db import models
from django.core.validators import FileExtensionValidator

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
    