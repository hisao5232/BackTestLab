from django.contrib import admin
from django.urls import path
from .views import screening_view
from .views import home

urlpatterns = [
    path('', home, name='home'),
    path('admin/', admin.site.urls),
    path('screening/', screening_view, name='screening'),
]

