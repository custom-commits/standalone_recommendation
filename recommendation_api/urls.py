
from django.contrib import admin
from django.urls import path
from core.views import post_method
from core.views import get_method


urlpatterns = [
    path('admin/', admin.site.urls),
    path('post/',post_method,name='POST'),
    path('get/',get_method,name='GET')
]
