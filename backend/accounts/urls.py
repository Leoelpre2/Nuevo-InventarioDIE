from django.urls import path

from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('registro/', views.register_view, name='register'),
    path('inicio/', views.dashboard_view, name='dashboard'),
    path('usuarios/', views.users_view, name='users'),
    path('articulos/nuevo/', views.product_entry_view, name='product_entry'),
    path('salir/', views.logout_view, name='logout'),
]
