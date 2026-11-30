from django.urls import path
from .views import ApiShopView

urlpatterns = [
    path('product/', ApiShopView.as_view(), name='product'),
    path('product/<int:pk>/', ApiShopView.as_view(), name='product-detail'),
]