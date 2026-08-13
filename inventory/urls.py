from django.urls import path
from .views import (
    ProfileView,
    CustomerCategoryListCreateView, CustomerCategoryDetailView,
    CustomerListCreateView, CustomerDetailView,
    ProductListCreateView, ProductDetailView,
    InvoiceListCreateView, InvoiceDetailView, InvoiceSummaryView,
)

urlpatterns = [
    path("profile/", ProfileView.as_view(), name="profile"),

    path("customer-categories/", CustomerCategoryListCreateView.as_view()),
    path("customer-categories/<int:pk>/", CustomerCategoryDetailView.as_view()),

    path("customers/", CustomerListCreateView.as_view()),
    path("customers/<int:pk>/", CustomerDetailView.as_view()),

    path("products/", ProductListCreateView.as_view()),
    path("products/<int:pk>/", ProductDetailView.as_view()),

    path("invoices/", InvoiceListCreateView.as_view()),
    path("invoices/<int:pk>/", InvoiceDetailView.as_view()),
    path("reports/invoice-summary/", InvoiceSummaryView.as_view()),
]
