from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),  # No usaremos admin para CRUD, pero puede quedar
    path('', include('productos.urls', namespace='productos')),
]
    