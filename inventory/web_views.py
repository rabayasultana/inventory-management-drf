from decimal import Decimal
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render
from .models import UserProfile, CustomerCategory, Customer, Product, Invoice


def home(request):
    context = {
        "product_count": Product.objects.count(),
        "customer_count": Customer.objects.count(),
        "invoice_count": Invoice.objects.count(),
        "category_count": CustomerCategory.objects.count(),
        "sales": Invoice.objects.aggregate(total=Sum("total"))["total"] or Decimal("0.00"),
        "products_sold": Invoice.objects.aggregate(total=Sum("quantity"))["total"] or 0,
    }
    return render(request, "home.html", context)


@login_required
def profile_page(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    if request.method == "POST":
        request.user.first_name = request.POST.get("first_name", "")
        request.user.last_name = request.POST.get("last_name", "")
        request.user.email = request.POST.get("email", "")
        request.user.save()
        profile.phone = request.POST.get("phone", "")
        profile.address = request.POST.get("address", "")
        profile.company_name = request.POST.get("company_name", "")
        profile.save()
        messages.success(request, "Profile updated successfully.")
        return redirect("profile-page")
    return render(request, "profile.html", {"profile": profile})


def category_list(request):
    return render(request, "categories/list.html", {"items": CustomerCategory.objects.all()})

@login_required
def category_create(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        description = request.POST.get("description", "")
        if not name:
            messages.error(request, "Category name is required.")
        else:
            CustomerCategory.objects.create(name=name, description=description)
            messages.success(request, "Category created.")
            return redirect("category-list")
    return render(request, "categories/form.html", {"title": "Add Customer Category"})

@login_required
def category_edit(request, pk):
    item = get_object_or_404(CustomerCategory, pk=pk)
    if request.method == "POST":
        item.name = request.POST.get("name", "").strip()
        item.description = request.POST.get("description", "")
        item.save()
        messages.success(request, "Category updated.")
        return redirect("category-list")
    return render(request, "categories/form.html", {"title": "Edit Customer Category", "item": item})

@login_required
def category_delete(request, pk):
    item = get_object_or_404(CustomerCategory, pk=pk)
    if request.method == "POST":
        item.delete()
        messages.success(request, "Category deleted.")
    return redirect("category-list")


def customer_list(request):
    return render(request, "customers/list.html", {"items": Customer.objects.select_related("category").all()})

@login_required
def customer_create(request):
    categories = CustomerCategory.objects.all()
    if request.method == "POST":
        Customer.objects.create(
            name=request.POST.get("name", "").strip(),
            email=request.POST.get("email", ""),
            phone=request.POST.get("phone", ""),
            address=request.POST.get("address", ""),
            category_id=request.POST.get("category") or None,
        )
        messages.success(request, "Customer created.")
        return redirect("customer-list")
    return render(request, "customers/form.html", {"title": "Add Customer", "categories": categories})

@login_required
def customer_edit(request, pk):
    item = get_object_or_404(Customer, pk=pk)
    categories = CustomerCategory.objects.all()
    if request.method == "POST":
        item.name = request.POST.get("name", "").strip()
        item.email = request.POST.get("email", "")
        item.phone = request.POST.get("phone", "")
        item.address = request.POST.get("address", "")
        item.category_id = request.POST.get("category") or None
        item.save()
        messages.success(request, "Customer updated.")
        return redirect("customer-list")
    return render(request, "customers/form.html", {"title": "Edit Customer", "item": item, "categories": categories})

@login_required
def customer_delete(request, pk):
    item = get_object_or_404(Customer, pk=pk)
    if request.method == "POST":
        item.delete()
        messages.success(request, "Customer deleted.")
    return redirect("customer-list")


def product_list(request):
    return render(request, "products/list.html", {"items": Product.objects.all()})

@login_required
def product_create(request):
    if request.method == "POST":
        Product.objects.create(
            name=request.POST.get("name", "").strip(),
            sku=request.POST.get("sku", "").strip(),
            description=request.POST.get("description", ""),
            quantity=int(request.POST.get("quantity") or 0),
            price=request.POST.get("price") or 0,
        )
        messages.success(request, "Product created.")
        return redirect("product-list")
    return render(request, "products/form.html", {"title": "Add Product"})

@login_required
def product_edit(request, pk):
    item = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        item.name = request.POST.get("name", "").strip()
        item.sku = request.POST.get("sku", "").strip()
        item.description = request.POST.get("description", "")
        item.quantity = int(request.POST.get("quantity") or 0)
        item.price = request.POST.get("price") or 0
        item.save()
        messages.success(request, "Product updated.")
        return redirect("product-list")
    return render(request, "products/form.html", {"title": "Edit Product", "item": item})

@login_required
def product_delete(request, pk):
    item = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        item.delete()
        messages.success(request, "Product deleted.")
    return redirect("product-list")


# @login_required
def invoice_list(request):
    return render(request, "invoices/list.html", {
        "items": Invoice.objects.select_related("customer", "product", "created_by").all()
    })


@login_required
def invoice_create(request):
    customers = Customer.objects.all()
    products = Product.objects.filter(quantity__gt=0)
    if request.method == "POST":
        product = get_object_or_404(Product, pk=request.POST.get("product"))
        quantity = int(request.POST.get("quantity") or 0)
        if quantity <= 0 or quantity > product.quantity:
            messages.error(request, f"Available stock: {product.quantity}.")
        else:
            invoice = Invoice.objects.create(
                invoice_number=request.POST.get("invoice_number", "").strip(),
                customer_id=request.POST.get("customer"),
                product=product,
                quantity=quantity,
                price=request.POST.get("price") or product.price,
                created_by=request.user,
            )
            product.quantity -= quantity
            product.save(update_fields=["quantity", "updated_at"])
            messages.success(request, "Invoice created.")
            return redirect("invoice-detail", pk=invoice.pk)
    return render(request, "invoices/form.html", {
        "customers": customers, "products": products, "title": "Create Invoice"
    })


@login_required
def invoice_detail(request, pk):
    item = get_object_or_404(Invoice.objects.select_related("customer", "product", "created_by"), pk=pk)
    return render(request, "invoices/detail.html", {"item": item})


@login_required
def invoice_delete(request, pk):
    item = get_object_or_404(Invoice, pk=pk)
    if request.method == "POST":
        product = item.product
        product.quantity += item.quantity
        product.save(update_fields=["quantity", "updated_at"])
        item.delete()
        messages.success(request, "Invoice deleted and stock restored.")
    return redirect("invoice-list")


# @login_required
def invoice_summary(request):
    invoices = Invoice.objects.all()
    context = {
        "total_invoices": invoices.count(),
        "total_sales": invoices.aggregate(total=Sum("total"))["total"] or Decimal("0.00"),
        "total_products_sold": invoices.aggregate(total=Sum("quantity"))["total"] or 0,
    }
    return render(request, "invoices/summary.html", context)
