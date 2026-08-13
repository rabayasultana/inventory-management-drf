from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, UserProfile, CustomerCategory, Customer, Product, Invoice

admin.site.register(User, UserAdmin)
admin.site.register(UserProfile)
admin.site.register(CustomerCategory)
admin.site.register(Customer)
admin.site.register(Product)
admin.site.register(Invoice)
