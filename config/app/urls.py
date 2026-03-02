from django.urls import path
from .views import index, category_create, category_update, category_delete, car_create, car_update, car_delete, get_car

    
urlpatterns = [
    path('', index, name='home'),
    path('category/create/', category_create, name='category_create'),
    path('category/update/<int:pk>/', category_update, name='category_update'),
    path('category/delete/<int:pk>/', category_delete, name='category_delete'),
    path('car/create/', car_create, name='car_create'),
    path('car/update/<int:pk>/', car_update, name='car_update'),
    path('car/delete/<int:pk>/', car_delete, name='car_delete'),
    path('car/<int:pk>/', get_car, name='get_car'),
]
