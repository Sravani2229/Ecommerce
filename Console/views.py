from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponseRedirect,JsonResponse
from django.contrib import messages
from .forms import ProductsForm
from .models import Products,Category_product_type,Sub_Category_product_name,Internal_brand,Category_tax_type,Sub_Category_tax_category,Internal_tax_percentage,Category_discount_type,Sub_Category_discount_value
from django.contrib.auth.decorators import login_required

from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage

def showProducts(request):
    products = Products.objects.all()
    page_num = request.GET.get('page')  # Creating the Total Page
    paginator = Paginator(products, 1)  # Setting total number of products in a page : 3

    try:
        products = paginator.page(page_num)  #
    except PageNotAnInteger:
        products = paginator.page(1)
    except EmptyPage:
        products = paginator.page(paginator.num_pages)

    return render(request, 'showProducts.html', {'products': products})

def productDetailsFunction(request, pk):
    product = get_object_or_404(Products, id=pk)
    return render(request, 'productDetails.html', {'product': product})

@login_required(login_url='accounts/login')
def addProduct(request):
    form = ProductsForm()

    if request.method == 'POST':
        form = ProductsForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('ShowProducts')

    return render(request, 'addProduct.html', {'form': form})

@login_required(login_url='accounts/login')
def updateProduct(request, pk):
    product = get_object_or_404(Products, id=pk)

    if request.method == 'POST':
        form = ProductsForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect('ShowProducts')

    form = ProductsForm(instance=product)
    return render(request, 'updateProduct.html', {'form': form})

@login_required(login_url='accounts/login')
def deleteProduct(request, pk):
    product = get_object_or_404(Products, id=pk)
    product.delete()
    return redirect('ShowProducts')

def productList(request):
    products = Products.objects.all()
    categories_product_type = Category_product_type.objects.all()
    subcategories_product_name = Sub_Category_product_name.objects.all()
    internal_brand = Internal_brand.objects.all()
    categories_tax_type = Category_tax_type.objects.all()  # Fixed variable name
    subcategories_tax_category = Sub_Category_tax_category.objects.all()
    internal_tax_percentage = Internal_tax_percentage.objects.all()
    categories_discount_type = Category_discount_type.objects.all()  # Fixed variable name
    subcategories_discount_value = Sub_Category_discount_value.objects.all()

    return render(request, 'productList.html', {
        'products': products,
        'categories_product_type':categories_product_type,
        'subcategories_product_name':subcategories_product_name,
        'internal_brand':internal_brand,
        'categories_tax_type':categories_tax_type,
        'subcategories_tax_category':subcategories_tax_category,
        'internal_tax_percentage':internal_tax_percentage,
        'categories_discount_type':categories_discount_type,
        'subcategories_discount_value':subcategories_discount_value,
    })

@login_required(login_url='accounts/login')
def productDelete(request, id):
    product = get_object_or_404(Products, id=id)

    if request.method == "POST":
        product.delete()
        return redirect('productList')

    return redirect('productList')

@login_required(login_url='accounts/login')
def EditProduct(request, pk):
    product = get_object_or_404(Products, id=pk)

    if request.method == "POST":
        form = ProductsForm(request.POST, request.FILES, instance=product)

        if form.is_valid():
            form.save()
            messages.success(request, "Product updated successfully.")
            return redirect('productList')
        else:
            messages.error(request, form.errors)

    return redirect('productList')

def productDetailsJson(request, pk):
    product = get_object_or_404(Products, id=pk)


    data = {
        'id': product.id,
        'product_type' : product.category_product_type.product_type if product.category_product_type else '',
        'product_name' : product.sub_category_product_name.product_name if product.sub_category_product_name else '',
        'brand' : product.internal_brand.brand if product.internal_brand else '',
        'tax_type' : product.category_tax_type.tax_type if product.category_tax_type else '',
        'tax_category' : product.sub_category_tax_category.tax_category if product.sub_category_tax_category else '',
        'tax_percentage' : product.internal_tax_percentage.tax_percentage if product.internal_tax_percentage else '',
        'discount_type' : product.category_discount_type.discount_type if product.category_discount_type else '',
        'discount_value' : product.sub_category_discount_value.discount_value if product.sub_category_discount_value else '',
        # 'Product_Name': product.Product_Name,
        'Product_Short_Description': product.product_short_description,
        # 'Product_Type': product.Product_Type,
        # 'Brand': product.Brand,
        'Model_Number': product.model_number,
        'sku': product.sku,
        'barcode': product.barcode,
        'base_price': str(product.base_price) if product.base_price else '',
        # 'selling_price': str(product.selling_price) if product.selling_price else '',
        # 'discount_type': product.discount_type,
        'selling_price': str(product.selling_price) if product.selling_price else '',
        'final_price': str(product.final_price) if product.final_price else '',
        'cost_price': str(product.cost_price) if product.cost_price else '',
        'profit_margin': str(product.profit_margin) if product.profit_margin else '',
        # 'tax_category': product.tax_category,
        # 'tax_percentage': str(product.tax_percentage) if product.tax_percentage else '',
        # 'tax_type': product.tax_type,
        'image': product.image.url if product.image else '',
        'barcode_image': product.barcode_image.url if product.barcode_image else ''
    }

    return JsonResponse(data)


@login_required(login_url='accounts/login')
def add_Product(request):
    if request.method == 'POST':
        form = ProductsForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product added successfully!')
            return redirect('productList')  # Change to your product list URL name
        else:
            print("Form errors:", form.errors)
            messages.error(request, 'Please correct the errors in the form.')
            return redirect('productList')
    return redirect('productList')


# def searchBar(request):
#     if request.method == 'GET':
#         query=request.GET.get('query')
#         if query:
#             products = Products.objects.filter(name__icontains=query)
#             return render(request,'searchbar.html',context={'products':products})
#         else:
#             print("No products found to show in the database")
#             return render(request,'searchbar.html',context={})

# Creating a function for searching the data from the database using the keyword
def searchBar(request):
    if request.method == 'GET':  # get = Get => True
        query = request.GET.get('query')  # query = 999, ABC, ABC99, ABC99$#$#
        if query:  # True
            # products = Products.objects.filter(Product_Name__icontains=query)  # 999 = 4 records found
            products = Products.objects.filter(
                sub_category_product_name__product_name__icontains=query
            )
            return render(request, 'searchbar.html', {"products": products})
        else:
            print("No Products Found to show in the Database")
            return render(request, 'searchbar.html', {})

