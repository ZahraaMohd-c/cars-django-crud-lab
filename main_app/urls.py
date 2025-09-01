
from django.urls import path
from . import views
from .root_redirect import root_redirect


urlpatterns = [
    path('', root_redirect, name='root_redirect'),
    path("auth/signup",views.SignUpView.as_view(), name="signup"),

    path('owners/', views.OwnerList.as_view(), name='owner_list'),
    path('owners/<int:owner_id>', views.OwnerDetails.as_view(), name='owner_details'),
    path('owners/new/', views.OwnerCreate.as_view(), name='owner_create'),
    path('owner/<int:owner_id>/edit/', views.OwnerUpdate.as_view(), name='owner_update'),
    path('owners/<int:owner_id>/delete/', views.OwnerDelete.as_view(), name='owner_delete'),


    path('cars/', views.CarList.as_view(), name='car_list'),
    path('cars/<int:car_id>/', views.CarDetails.as_view(), name='car_details'),
    path('cars/new', views.CarCreate.as_view(), name='car_create'),
    path('cars/<int:car_id>/edit/', views.CarUpdate.as_view(), name='car_update'),
    path('cars/<int:car_id>/delete/', views.CarDelete.as_view(), name='car_delete')
]
