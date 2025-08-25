from xml.etree.ElementInclude import include

from django.urls import path

from app import views

urlpatterns = [
    path('',views.telefonlar_royxati,name='telefonlar_royxati'),
    path('yangi/',views.telefon_qoshish,name='telefon_qoshish'),
    path('ochirish/<int:pk>/',views.telefon_ochirish,name='telefon_ochirish')
]