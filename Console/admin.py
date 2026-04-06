from django.contrib import admin

# Register your models here.
from .models import Products,Category_product_type,Sub_Category_product_name,Internal_brand,Category_tax_type,Sub_Category_tax_category,Internal_tax_percentage,Category_discount_type,Sub_Category_discount_value

class Products_1(admin.ModelAdmin):
    list_display = ('sub_category_product_name','model_number','product_short_description','category_product_type','internal_brand')
    list_filter = ('sub_category_product_name',)
    search_filter = ('sub_category_product_name','model_number')
    list_display_links = ('sub_category_product_name','model_number')
    # list_editable = ('Product_Name','Model_Number')
    ordering = ('selling_price',)
    # exclude = ('sku',)
admin.site.register(Products,Products_1)
admin.site.register(Category_product_type)
admin.site.register(Sub_Category_product_name)
admin.site.register(Internal_brand)
admin.site.register(Category_tax_type)
admin.site.register(Sub_Category_tax_category)
admin.site.register(Internal_tax_percentage)
admin.site.register(Category_discount_type)
admin.site.register(Sub_Category_discount_value)