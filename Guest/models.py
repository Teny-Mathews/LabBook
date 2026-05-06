from django.db import models
from Admin.models import *
# Create your models here.

class tbl_user(models.Model):
    user_name=models.CharField(max_length=50)
    user_email=models.CharField(max_length=50)
    user_contact=models.CharField(max_length=50)
    user_address=models.CharField(max_length=50)
    user_gender=models.CharField(max_length=50)
    user_password=models.CharField(max_length=50)  
    user_dob=models.DateField()
    place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)
    user_photo=models.FileField(upload_to="Assets/User/Photo/")
 

class tbl_lab(models.Model):
    lab_name=models.CharField(max_length=50) 
    lab_email=models.CharField(max_length=50)
    lab_contact=models.CharField(max_length=50)
    lab_address=models.CharField(max_length=50) 
    lab_photo=models.FileField(upload_to="Assets/User/Photo/")
    lab_proof=models.FileField(upload_to="Assets/User/Photo/")
    place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)
    lab_password=models.CharField(max_length=50) 
    lab_status=models.IntegerField(default=0)      
        

