from django.urls import path
from . import views

app_name = 'checker'

urlpatterns = [
    path('', views.home, name='home'),
    path('check/', views.check_solution, name='check_solution'),
    path('simplify/', views.simplify_expression, name='simplify'),
    path('derivative/', views.derivative_check, name='derivative'),
    path('integral/', views.integral_check, name='integral'),
    path('equation/', views.equation_check, name='equation'),
    path('graph/', views.graph_view, name='graph'),
    path('differential/', views.differential_check, name='differential'),
    path('about/', views.about, name='about'),
]
