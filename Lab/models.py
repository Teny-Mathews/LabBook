from django.db import models
from Admin.models import *
from Guest.models import *

class tbl_labtechnician(models.Model):
    labtechnician_name=models.CharField(max_length=50)
    labtechnician_email=models.CharField(max_length=50)
    labtechnician_contact=models.CharField(max_length=50)
    labtechnician_address=models.CharField(max_length=50)
    labtechnician_photo=models.FileField(upload_to="Assets/User/Photo/") 
    place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)
    labtechnician_password=models.CharField(max_length=50)
    labtechnician_status=models.IntegerField(default=0) 
    labtechnician_lab=models.ForeignKey(tbl_lab,on_delete=models.CASCADE,null=True)

class tbl_labtests(models.Model):
    labtests_amount=models.CharField(max_length=50)      
    labtests_lab =models.ForeignKey(tbl_lab,on_delete=models.CASCADE)  
    test =models.ForeignKey(tbl_test,on_delete=models.CASCADE,null=True)  

class tbl_labtestsub(models.Model):
    labtests_subtest = models.ForeignKey(tbl_subtest, on_delete=models.CASCADE,null=True) 
    labtest = models.ForeignKey(tbl_labtests, on_delete=models.CASCADE,null=True) 




