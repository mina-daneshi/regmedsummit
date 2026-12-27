from django.contrib import admin

# Register your models here.

from .models import *


@admin.register(AudienceRegistration)
class AudienceRegistrationAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'university_degree', 'student_number', 'national_id', 'entry_year', 'telegram_id', 'created_at')
    search_fields = ('full_name', 'student_number', 'national_id', 'telegram_id')
    list_filter = ('entry_year', 'created_at')


admin.site.register(Reservation)