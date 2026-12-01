from django.urls import path
from .import views 

urlpatterns = [
    path('', views.index, name='home'),
    path('menyu/', views.menu, name='menu'),
    path('malumot/', views.about, name='about_us'),
    path('xodimlar/', views.staff, name='staff'),
    path('aloqa/', views.contact, name='contact'),
    path('filiallar/', views.branch, name='branch'),
    path('savat/', views.savat, name='cart'),
    path('savat/<int:key>/', views.savat, name='cart_success'),
    path('add/savat/<int:ovqat_id>/', views.add_savat, name='add_savat'),
    path('remove/savat/<int:savat_id>/', views.remove_savat, name='remove_savat'),
    path('remove/savat/<int:savat_id>/<int:one_delete>/', views.remove_savat, name='one_delete_savat'),
    path('clear/savat', views.clear_savat, name='clear_savat'),
    path('order/', views.order, name='order'),
    path('reservation/', views.reservation, name='reservation'),
]


