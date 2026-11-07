import json
from pathlib import Path
from django.conf import settings
from django.shortcuts import render, redirect
from django.http import JsonResponse, HttpResponse, FileResponse
from django.views.decorators.csrf import csrf_exempt

from.models import *
# Create your views here.

def index(request):
    if request.method == 'GET':
        return render(request, "index.html", {
                          'reservation_open' : Reservation.objects.count() < 80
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