from django.db import models
from Lab.models import *



class tbl_report(models.Model):
    report_title=models.CharField(max_length=50)  
    report_des=models.CharField(max_length=50)     
    report_file=models.FileField(upload_to="Assets/Report/File/")
    tech_id=models.ForeignKey(tbl_labtechnician,on_delete=models.CASCADE) 
    user_id=models.ForeignKey(tbl_user,on_delete=models.CASCADE)
    report_status=models.IntegerField(default=0) 
