from django.contrib import admin
from django.urls import path, include
from students import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),   # Home Page
    path('students/', include('students.urls')), # Django will look inside the students app’s urls.py file for further routing rules
]
