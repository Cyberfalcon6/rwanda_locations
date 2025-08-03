from django.urls import path
from . import views 
urlpatterns = [
    path('', views.dashboard, name="dashboard"),
    path('initialize/', views.initialize, name=""),
    path('get_province/', views.getProvince, name=""),
    path('add_province/', views.addProvince, name=""),
    path('add_district/', views.addDistrict, name=""),
    path('get_district/', views.getDistrict, name=""),
    path('get_cell/', views.getCell, name=""),
    path('get_village/', views.getVillage, name=""),
    path('get_sector/', views.getSector, name=""),
    path('clear_province/', views.clearProvinces, name=""),
    path('clear_district/', views.clearDistricts, name=""),
    path('clear_sector/', views.clearSectors, name=""),
]