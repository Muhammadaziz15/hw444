from rest_framework.generics import CreateAPIView, ListAPIView, RetrieveAPIView, UpdateAPIView, DestroyAPIView
from .serializer import ProductSerializer
from rest_framework import mixins
from rest_framework.viewsets import GenericViewSet
from apps.products.models import  ModelProduct, Product, ModelProductSerializer

class ModelProductAPI(GenericViewSet,
                    mixins.ListModelMixin,
                    mixins.CreateModelMixin,
                    mixins.RetrieveModelMixin,
                    mixins.UpdateModelMixin,
                    mixins.DestroyModelMixin):
    queryset = ModelProduct.objects.all()
    serializer_class = ModelProductSerializer
    
class ProductAPI(GenericViewSet,
                mixins.ListModelMixin,
                mixins.CreateModelMixin,
                mixins.UpdateModelMixin,
                mixins.RetrieveModelMixin,
                mixins.DestroyModelMixin):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
