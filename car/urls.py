from django.urls import path
from .views import CarListCreateView, CarDetailUpdateDeleteView, CategoryListCreateView, CategoryDetailUpdateDeleteView

urlpatterns = [
    path('car/', CarListCreateView.as_view(), name='car'),
    path('car/int:car_id/', CarDetailUpdateDeleteView.as_view(), name='car'),
    path('category/', CategoryListCreateView.as_view(), name='category'),
    path('category/int:category_id/', CategoryDetailUpdateDeleteView.as_view(), name='category'),
]