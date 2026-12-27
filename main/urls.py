from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("soon", views.soon, name="soon"),
    path("authors-guide/", views.authors_guide, name="authors_guide"),
    path("scientific-topics/", views.scientific_topics, name="scientific_topics"),
    path("reserve", views.reserve, name="reserve"),
    path("audience-register", views.audience_register, name="audience_register"),
    path('media/<path:filename>',views.media, name='media')
]
