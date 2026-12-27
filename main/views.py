import json
import re
from pathlib import Path
from django.conf import settings
from django.core.exceptions import ValidationError
from django.shortcuts import render, redirect
from django.http import JsonResponse, HttpResponse, FileResponse
from django.views.decorators.csrf import csrf_exempt

from.models import *


def normalize_digits(value):
    return value.translate(str.maketrans('۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩', '01234567890123456789'))


# Create your views here.

def index(request):
    if request.method == 'GET':
        audience_count = AudienceRegistration.objects.count()
        return render(request, "index.html", {
                          'reservation_open' : Reservation.objects.count() < 80,
                          'audience_remaining': max(0, AUDIENCE_CAPACITY - audience_count),
                          'audience_open': audience_count < AUDIENCE_CAPACITY,
                          'audience_capacity': AUDIENCE_CAPACITY,
                      })

def soon(request):
    if request.method == 'GET':
        return render(request, "soon.html")


def authors_guide(request):
    return render(request, "document_page.html", {
        "page_title": "راهنمای نویسندگان",
        "page_intro": "راهنمای ارسال خلاصه مقالات سمینار اهدای عضو، پیوند اعضا و پزشکی بازساختی",
        "document_title": "گایدلاین دریافت خلاصه مقالات",
        "document_url": "docs/author-guidelines.pdf",
        "download_name": "گایدلاین-دریافت-خلاصه-مقالات.pdf",
        "document_note": "فقط چکیده مقاله را ارسال کنید؛ ارسال متن کامل مقاله مورد نیاز نیست.",
        "sections": [
            {
                "title": "موارد ضروری هنگام ارسال",
                "items": [
                    "دو فایل از چکیده آماده کنید: یک نسخه با نام و وابستگی سازمانی نویسندگان و یک نسخه بدون مشخصات نویسندگان.",
                    "انتخاب مقاله و نحوه ارائه آن بر عهده کمیته علمی و داوران سمینار است.",
                    "فرستنده مسئول اطلاع‌رسانی به سایر نویسندگان و صحت علمی و ادبی محتوای ارسال‌شده است.",
                    "برای مقاله‌های غیرمروری، درج کد اخلاق معتبر ضروری است؛ برای کارآزمایی بالینی نیز کد ثبت IRCT یا کد معتبر کشور مربوط درج شود.",
                ],
            },
            {
                "title": "ساختار و قالب نگارش",
                "items": [
                    "عنوان مقاله: فارسی با قلم B Nazanin و انگلیسی با قلم Times New Roman، اندازه ۱۴ و پررنگ.",
                    "نام نویسندگان: اندازه ۱۲؛ نام نویسنده ارائه‌دهنده زیرخط‌دار باشد. وابستگی سازمانی اندازه ۱۰ و ایمیل اندازه ۹ باشد.",
                    "متن چکیده: اندازه ۱۲ و عنوان‌های درون متن پررنگ؛ چکیده فارسی با B Nazanin و انگلیسی با Times New Roman.",
                    "حداکثر حجم چکیده برای انواع مقالات ۵۰۰ کلمه است؛ نام نویسندگان و وابستگی سازمانی در شمارش کلمات منظور نمی‌شوند.",
                ],
            },
            {
                "title": "اجزای چکیده بر اساس نوع مقاله",
                "items": [
                    "مقاله اصیل: مقدمه و هدف، مواد و روش‌ها، یافته‌ها، نتیجه‌گیری و ۳ تا ۵ کلیدواژه.",
                    "مروری سیستماتیک: مقدمه، روش جست‌وجو، یافته‌ها، نتیجه‌گیری و ۳ تا ۵ کلیدواژه.",
                    "گزارش مورد: مقدمه، گزارش بیمار، نتیجه‌گیری و ۳ تا ۵ کلیدواژه.",
                    "مقاله کیفی: مقدمه، روش بررسی، یافته‌ها، نتیجه‌گیری و ۳ تا ۵ کلیدواژه.",
                    "مقاله مروری غیرسیستماتیک تنها همراه با جدول مقالات مرورشده پذیرفته می‌شود.",
                ],
            },
        ],
    })


def scientific_topics(request):
    return render(request, "document_page.html", {
        "page_title": "محورهای علمی",
        "page_intro": "محورهای علمی دریافت خلاصه مقالات سمینار",
        "document_title": "محورهای علمی سمینار",
        "document_url": "docs/scientific-topics.pdf",
        "download_name": "محورهای-علمی-سمینار.pdf",
        "document_note": "محورهای علمی زیر و فایل PDF را برای آشنایی با موضوعات قابل ارسال چکیده مقاله مطالعه کنید.",
        "sections": [
            {
                "title": "محورهای دریافت چکیده",
                "items": [
                    "چالش‌ها و راهبردهای نوین در اهدای عضو و فراهم‌آوری اعضای پیوندی",
                    "فناوری‌های نوین حفظ، نگهداری و ارتقای کیفیت اعضای اهدایی",
                    "چالش‌ها، پیشرفت‌ها و چشم‌اندازهای نوین در پیوند اعضا و بافت‌ها",
                    "هوش مصنوعی و فناوری‌های دیجیتال در پیوند اعضا و پزشکی بازساختی",
                    "سلول‌درمانی، سلول‌های بنیادی و مهندسی بافت",
                    "فناوری‌های نوین پزشکی بازساختی",
                    "ملاحظات اخلاقی، حقوقی و تجاری‌سازی فناوری‌های نوین در پیوند اعضا و پزشکی بازساختی",
                ],
            },
        ],
    })


@csrf_exempt
def reserve(request):
    if request.method == 'POST':
        if Reservation.objects.count() < 80:
            try:
                a = Reservation(
                    full_name = request.POST['full_name'],
                    phone_number = request.POST['phone_number'],
                    field = request.POST['field'],
                    degree = request.POST['degree'],
                    document = request.FILES['document']
                )
                a.save()
                return JsonResponse({"message": "ثبت نام با موفقیت انجام شد."}, status=201)
            except Exception as e:
                return JsonResponse({"message": e}, status=400)
        return JsonResponse({"message": "ظرفیت تکمیل شده و ثبت نام جدید امکان پذیر نیست."}, status=400)
    return JsonResponse({"message": "POST request required."}, status=400)

def audience_register(request):
    if request.method != 'POST':
        return JsonResponse({"message": "POST request required."}, status=400)

    if AudienceRegistration.objects.count() >= AUDIENCE_CAPACITY:
        return JsonResponse({"message": "ظرفیت ثبت نام دانشجویان و مستمعان آزاد تکمیل شده است."}, status=400)

    full_name = request.POST.get('full_name', '').strip()
    field = request.POST.get('field', '').strip()
    university_degree = request.POST.get('university_degree', '').strip()
    student_number = normalize_digits(request.POST.get('student_number', '').strip())
    national_id = normalize_digits(request.POST.get('national_id', '').strip())
    telegram_id = request.POST.get('telegram_id', '').strip()
    entry_year = normalize_digits(request.POST.get('entry_year', '').strip())
    student_card = request.FILES.get('student_card')

    if not all([full_name, field, university_degree, student_number, national_id, entry_year, student_card]):
        return JsonResponse({"message": "لطفاً تمام فیلدهای الزامی را تکمیل کنید."}, status=400)

    if not re.fullmatch(r'\d{10}', national_id):
        return JsonResponse({"message": "شماره ملی باید ۱۰ رقم باشد."}, status=400)

    if not re.fullmatch(r'\d{4}', entry_year):
        return JsonResponse({"message": "سال ورودی باید یک عدد ۴ رقمی باشد."}, status=400)

    if student_card.size > 5 * 1024 * 1024:
        return JsonResponse({"message": "حجم تصویر کارت دانشجویی نباید بیشتر از ۵ مگابایت باشد."}, status=400)

    registration = AudienceRegistration(
        full_name=full_name,
        field=field,
        university_degree=university_degree,
        student_number=student_number,
        national_id=national_id,
        student_card=student_card,
        telegram_id=telegram_id,
        entry_year=entry_year,
    )

    try:
        registration.full_clean()
        registration.save()
    except ValidationError:
        return JsonResponse({"message": "فرمت تصویر کارت دانشجویی باید JPG، PNG یا WEBP باشد."}, status=400)
    except Exception:
        return JsonResponse({"message": "ثبت نام ناموفق بود. لطفاً دوباره تلاش کنید."}, status=400)

    remaining = max(0, AUDIENCE_CAPACITY - AudienceRegistration.objects.count())
    return JsonResponse({
        "message": "ثبت نام با موفقیت انجام شد.",
        "remaining": remaining,
    }, status=201)


def media(request, filename):
    if not (request.user.is_authenticated and request.user.is_superuser):
        return HttpResponse('Forbidden', status=403)

    media_root = Path(settings.MEDIA_ROOT).resolve()
    file_path = (media_root / filename).resolve()

    if media_root != file_path and media_root not in file_path.parents:
        return HttpResponse('Forbidden', status=403)

    if not file_path.is_file():
        return HttpResponse('Not Found', status=404)

    return FileResponse(
        open(file_path, 'rb'),
        as_attachment=False,
        filename=file_path.name,
        )