from django.db import models

# Create your models here.


class Employee(models.Model):

    empid = models.IntegerField()
    name = models.CharField()
    deptname = models.CharField()
    salary = models.IntegerField()
    designation = models.CharField()
    image = models.ImageField(upload_to='employee_images')

