from django.db.models import Sum, F, DecimalField, ExpressionWrapper
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import UserProfile, CustomerCategory, Customer, Product, Invoice
from .serializers import (
    UserProfileSerializer, CustomerCategorySerializer,
    CustomerSerializer, ProductSerializer, InvoiceSerializer
)
from .permissions import IsAuthenticatedOrReadOnly


class ProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        profile, _ = UserProfile.objects.get_or_create(user=self.request.user)
        return profile


class CustomerCategoryListCreateView(generics.ListCreateAPIView):
    queryset = CustomerCategory.objects.all()
    serializer_class = CustomerCategorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class CustomerCategoryDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = CustomerCategory.objects.all()
    serializer_class = CustomerCategorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class CustomerListCreateView(generics.ListCreateAPIView):
    queryset = Customer.objects.select_related("category").all()
    serializer_class = CustomerSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class CustomerDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ProductListCreateView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class InvoiceListCreateView(generics.ListCreateAPIView):
    queryset = Invoice.objects.select_related("customer", "product", "created_by").all()
    serializer_class = InvoiceSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        invoice = serializer.save(created_by=self.request.user)
        product = invoice.product
        product.quantity -= invoice.quantity
        product.save(update_fields=["quantity", "updated_at"])


class InvoiceDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Invoice.objects.select_related("customer", "product", "created_by").all()
    serializer_class = InvoiceSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class InvoiceSummaryView(APIView):
    # permission_classes = [permissions.IsAuthenticated]
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request):
        invoice_qs = Invoice.objects.all()
        summary = invoice_qs.aggregate(
            total_invoices=Sum("id"),
            total_sales=Sum("total"),
            total_products_sold=Sum("quantity"),
        )
        summary["total_invoices"] = invoice_qs.count()
        summary["total_sales"] = summary["total_sales"] or 0
        summary["total_products_sold"] = summary["total_products_sold"] or 0
        return Response(summary)
