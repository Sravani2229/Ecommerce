# from django.urls import path
# from . import views
#
# urlpatterns = [
#     path('', views.showProducts, name='ShowProducts'),
#     path('product/<int:pk>', views.productDetailsFunction, name='ProductDetails'),
#     path('addProduct', views.addProduct, name='AddProduct'),
#     path('updateProduct/<int:pk>', views.updateProduct, name='UpdateProduct'),
#     path('deleteProduct/<int:pk>', views.deleteProduct, name='DeleteProduct'),
#
# path('productList/', views.productList, name='productList'),
# path('productDelete/<int:id>/', views.productDelete, name='productDelete'),
# path('productDeleteSession/', views.productDelete1, name='productDelete1'),
# path('EditProduct/<int:pk>/', views.EditProduct, name='EditProduct'),
# path('productJson/<int:pk>/', views.productDetailsJson, name='productDetailsJson'),
#
# ]


from django.urls import path
from . import views

urlpatterns = [

    path('', views.showProducts, name='ShowProducts'),
    path('product/<int:pk>/', views.productDetailsFunction, name='ProductDetails'),
    path('addProduct/', views.addProduct, name='AddProduct'),
    path('updateProduct/<int:pk>/', views.updateProduct, name='UpdateProduct'),
    path('deleteProduct/<int:pk>/', views.deleteProduct, name='DeleteProduct'),

    # list page
    path('productList/', views.productList, name='productList'),

    # modal delete
    path('productDelete/<int:id>/', views.productDelete, name='productDelete'),

    # modal edit
    path('EditProduct/<int:pk>/', views.EditProduct, name='EditProduct'),

    # ajax json
    path('productJson/<int:pk>/', views.productDetailsJson, name='productDetailsJson'),

    path('add_Product/', views.add_Product, name='add_Product'),

    path('search/',views.searchBar,name='search'),


]
