from django.urls import path
from . import views

app_name = 'productos'

urlpatterns = [
    # Productos
    path('', views.producto_list, name='producto_list'),
    path('productos/create/', views.producto_create, name='producto_create'),
    path('productos/<int:pk>/edit/', views.producto_edit, name='producto_edit'),
    path('productos/<int:pk>/delete/', views.producto_delete, name='producto_delete'),

    # Proveedores
    path('proveedores/', views.proveedor_list, name='proveedor_list'),
    path('proveedores/create/', views.proveedor_create, name='proveedor_create'),
    path('proveedores/<int:pk>/edit/', views.proveedor_edit, name='proveedor_edit'),
    path('proveedores/<int:pk>/delete/', views.proveedor_delete, name='proveedor_delete'),
]
