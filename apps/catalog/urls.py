from django.urls import path
from .views import CarListView, ProductListView, ProductDetailView

app_name = "catalog"


urlpatterns = [
    path("products/", ProductListView.as_view(), name="product-list"),
    path("products/<str:slug>/", ProductDetailView.as_view(), name="product-detail"),
    path("cars/", CarListView.as_view(), name="car-list"),
]
