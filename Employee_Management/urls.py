"""
URL configuration for Employee_Management project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from Employee_App import views



app_name = 'Employee_App'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('add',views.Add.as_view(),name='add'),
    path('',views.EmployeeList.as_view(),name='employeeslist'),
    path('delete/<int:i>',views.Delete.as_view(),name='delete'),
    path('view/<int:i>',views.View.as_view(),name='view'),
    path('edit/<int:i>',views.Edit.as_view(),name='edit')
]



from django.conf.urls.static import static
from django.conf import settings

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
