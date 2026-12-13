from rest_framework.generics import RetrieveAPIView, ListAPIView
from .models import Car, Product
from .serializers import CarSerializer, ProductDetailSerializer, ProductListSerializer
from rest_framework.permissions import AllowAny
from rest_framework.pagination import PageNumberPagination
from rest_framework.filters import SearchFilter


class ProductPagination(PageNumberPagination):
    page_size = 20


class CarListView(ListAPIView):
    permission_classes = [AllowAny]
    queryset = Car.objects.all().order_by("name")
    serializer_class = CarSerializer
    pagination_class = None


class ProductListView(ListAPIView):
    permission_classes = [AllowAny]
    queryset = Product.objects.filter(is_active=True).select_related(
        "category", "brand"
    ).prefetch_related(
        "cars", "images"
    ).order_by("-created_at")
    serializer_class = ProductListSerializer
    pagination_class = ProductPagination
    filter_backends = [SearchFilter]
    search_fields = ["name", "description", "model", "slug", "brand__name", "category__name", "cars__name"]


class ProductDetailView(RetrieveAPIView):
    permission_classes = [AllowAny]
    queryset = Product.objects.filter(is_active=True).select_related("category", "brand").prefetch_related("cars", "images")
    serializer_class = ProductDetailSerializer
    lookup_field = "slug"




# --- QUERY OPTIMIZATION ---
# select_related → ForeignKey / OneToOne
# prefetch_related → ManyToMany / Reverse FK
