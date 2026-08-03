from django.db import models
from assets.models import *
from django.contrib.auth.models import User

# Create your models here.

class CrudMod(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    
    id = models.AutoField(primary_key=True)
    stu_name = models.CharField(max_length=100)
    stu_description = models.TextField()
    stu_image = models.ImageField(upload_to='crudsrc')


class CrudSchoolMod(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    telugu = models.IntegerField()
    English = models.IntegerField()
    hindi = models.IntegerField()
    total = models.IntegerField()