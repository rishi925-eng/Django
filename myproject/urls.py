from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('exp1/', include('Exp1.urls')), 
    path('exp2/', include('Exp2.urls')),
]

