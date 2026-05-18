from urllib.request import Request

from django.shortcuts import render, redirect
from django.views import View

from Employee_App.forms import EmployeeForm
from Employee_App.models import Employee


# Create your views here.


class Add(View):

    def get(self,request):

        form_instance = EmployeeForm()
        context = {'form':form_instance}

        return render(request,'add.html',context)

    def post(self,request):
        print(request.POST,request.FILES)
        form_instance = EmployeeForm(request.POST,request.FILES)
        if form_instance.is_valid():
            print('hello')
            form_instance.save()

            return redirect('employeeslist')

class EmployeeList(View):

    def get(self,request):
        e = Employee.objects.all()
        context = {'employee': e}
        return render(request,'employeeslist.html',context)


class Delete(View):

    def get(self,request,i):

        e = Employee.objects.get(id=i)
        e.delete()
        return redirect('employeeslist')


class View(View):

    def get(self,request,i):
        e = Employee.objects.get(id=i)
        context = {'employee':e}

        return render(request,'view.html',context)


class Edit(View):

     def get(self,request,i):
         e = Employee.objects.get(id=i)
         form_instance = EmployeeForm(instance=e)
         context = {'form':form_instance}
         return render(request,'Edit.html',context)

     def post(self,request,i):
         e = Employee.objects.get(id=i)
         form_instance = EmployeeForm(request.POST,request.FILES,instance=e)
         if form_instance.is_valid():
             form_instance.save()

             return redirect('employeeslist')



