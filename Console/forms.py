from django import forms
from .models import Products,Category_product_type,Sub_Category_product_name,Internal_brand,Category_tax_type,Sub_Category_tax_category,Internal_tax_percentage,Category_discount_type,Sub_Category_discount_value

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category_product_type
        fields = '__all__'
        widgets = {
            'product_type': forms.TextInput(attrs={'class':'form-control'})
        }

class SubCategoryForm(forms.ModelForm):
    class Meta:
        model = Sub_Category_product_name
        fields = '__all__'
        widgets = {
            'category_product_type': forms.Select(attrs={'class':'form-control'}),
            'product_name': forms.TextInput(attrs={'class':'form-control'})
        }

class InternalCategoryForm(forms.ModelForm):
    class Meta:
        model = Internal_brand
        fields = '__all__'
        widgets = {
            'category_product_type': forms.Select(attrs={'class':'form-control'}),
            'sub_category_product_name': forms.Select(attrs={'class': 'form-control'}),
            'brand': forms.TextInput(attrs={'class':'form-control'})
        }


class CategoryForm1(forms.ModelForm):
    class Meta:
        model = Category_tax_type
        fields = '__all__'
        widgets = {
            'tax_type': forms.TextInput(attrs={'class': 'form-control'})
        }


class SubCategoryForm1(forms.ModelForm):
    class Meta:
        model = Sub_Category_tax_category
        fields = '__all__'
        widgets = {
            'category_tax_type': forms.Select(attrs={'class': 'form-control'}),
            'tax_category': forms.TextInput(attrs={'class': 'form-control'})
        }


class InternalCategoryForm1(forms.ModelForm):
    class Meta:
        model = Internal_tax_percentage
        fields = '__all__'
        widgets = {
            'category_tax_type': forms.Select(attrs={'class': 'form-control'}),
            'sub_category_tax_category': forms.Select(attrs={'class': 'form-control'}),
            'tax_percentage': forms.NumberInput(attrs={'class': 'form-control'})
        }

class CategoryForm2(forms.ModelForm):
    class Meta:
        model = Category_discount_type
        fields = '__all__'
        widgets = {
            'discount_type': forms.TextInput(attrs={'class':'form-control'})
        }

class SubCategoryForm2(forms.ModelForm):
    class Meta:
        model = Sub_Category_discount_value
        fields = '__all__'
        widgets = {
            'category_discount_type': forms.Select(attrs={'class':'form-control'}),
            'discount_value': forms.NumberInput(attrs={'class':'form-control'})
        }


# class ProductsForm(forms.ModelForm):
#     class Meta:
#         model = Products
#         # fields=['image','Product_Name','selling_price','Product_Short_Description']
#         fields='__all__'
#         widgets={
#             'image':forms.FileInput(attrs={'class':'form-control'}),
#             'Product_Name':forms.TextInput(attrs={'class':'form-control'}),
#             'selling_price':forms.NumberInput(attrs={'class':'form-control'}),
#             'Product_Short_Description':forms.TextInput(attrs={'class':'form-control'}),
#         }

class ProductsForm(forms.ModelForm):
    class Meta:
        model = Products
        fields = '__all__'
        widgets = {
            'image': forms.FileInput(attrs={'class': 'form-control'}),
            'product_short_description': forms.TextInput(attrs={'class': 'form-control'}),
            'model_number': forms.TextInput(attrs={'class': 'form-control'}),
            'sku': forms.TextInput(attrs={'class': 'form-control'}),
            'barcode': forms.TextInput(attrs={'class': 'form-control'}),
            'barcode_image': forms.FileInput(attrs={'class': 'form-control'}),
            'base_price': forms.NumberInput(attrs={'class': 'form-control'}),
            'selling_price': forms.NumberInput(attrs={'class': 'form-control'}),
            'final_price': forms.NumberInput(attrs={'class': 'form-control'}),
            'cost_price': forms.NumberInput(attrs={'class': 'form-control'}),
            'profit_margin': forms.NumberInput(attrs={'class': 'form-control'}),

            'category_product_type': forms.Select(attrs={'class': 'form-control'}),
            'sub_category_product_name': forms.Select(attrs={'class': 'form-control'}),
            'internal_brand': forms.Select(attrs={'class': 'form-control'}),

            'category_tax_type': forms.Select(attrs={'class': 'form-control'}),
            'sub_category_tax_category': forms.Select(attrs={'class': 'form-control'}),
            'internal_tax_percentage': forms.Select(attrs={'class': 'form-control'}),

            'category_discount_type': forms.Select(attrs={'class': 'form-control'}),
            'sub_category_discount_value': forms.Select(attrs={'class': 'form-control'}),
        }