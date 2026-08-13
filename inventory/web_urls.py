from django.urls import path
from .web_views import (
    home, profile_page,
    category_list, category_create, category_edit, category_delete,
    customer_list, customer_create, customer_edit, customer_delete,
    product_list, product_create, product_edit, product_delete,
    invoice_list, invoice_create, invoice_detail, invoice_delete,
    invoice_summary,
)

urlpatterns = [
    path("", home, name="home"),
    path("profile/", profile_page, name="profile-page"),

    path("categories/", category_list, name="category-list"),
    path("categories/create/", category_create, name="category-create"),
    path("categories/<int:pk>/edit/", category_edit, name="category-edit"),
    path("categories/<int:pk>/delete/", category_delete, name="category-delete"),

    path("customers/", customer_list, name="customer-list"),
    path("customers/create/", customer_create, name="customer-create"),
    path("customers/<int:pk>/edit/", customer_edit, name="customer-edit"),
    path("customers/<int:pk>/delete/", customer_delete, name="customer-delete"),

    path("products/", product_list, name="product-list"),
    path("products/create/", product_create, name="product-create"),
    path("products/<int:pk>/edit/", product_edit, name="product-edit"),
    path("products/<int:pk>/delete/", product_delete, name="product-delete"),

    path("invoices/", invoice_list, name="invoice-list"),
    path("invoices/create/", invoice_create, name="invoice-create"),
    path("invoices/<int:pk>/", invoice_detail, name="invoice-detail"),
    path("invoices/<int:pk>/delete/", invoice_delete, name="invoice-delete"),
    path("invoice-summary/", invoice_summary, name="invoice-summary"),
]
