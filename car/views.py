from rest_framework.exceptions import NotFound
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView

from .models import Car, Category
from .serializers import CarSerializer, CarSerializerAdmin, CategorySerializer, CategorySerializerAdmin




class CarListCreateView(ListCreateAPIView ):
    serializer_class = CarSerializer

    def get_queryset(self):
        return Car.objects.all()
    
    def get_serializer_class(self):
        if self.request.user.is_staff:
           return CarSerializerAdmin
        else:
           return CarSerializer


class CarDetailUpdateDeleteView(RetrieveUpdateDestroyAPIView):
    queryset = Car.objects.all()
    serializer_class = CarSerializer
    lookup_url_kwarg = 'car_id'
    lookup_field = 'pk'


    def get_object(self):
        car = self.queryset.get(pk=self.kwargs.get('car_id'))
        return car







class CategoryListCreateView(ListCreateAPIView ):
    serializer_class = CategorySerializer

    def get_queryset(self):
        return Category.objects.all()
    
    def get_serializer_class(self):
        if self.request.user.is_staff:
           return CategorySerializerAdmin
        else:
           return CategorySerializer



class CategoryDetailUpdateDeleteView(RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    lookup_url_kwarg = 'category_id'
    lookup_field = 'pk'


    def get_object(self):
        category = self.queryset.get(pk=self.kwargs.get('category_id'))
        return category











