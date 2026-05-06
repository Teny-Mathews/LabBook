from django.db import models
from Lab.models import *
from User.models import *

class tbl_familymember(models.Model):
    member_name=models.CharField(max_length=50)
    member_dob=models.DateField()
    member_gender=models.CharField(max_length=50)
    member_contact=models.CharField(max_length=50)
    user=models.ForeignKey(tbl_user, on_delete=models.CASCADE)

class tbl_testbooking(models.Model):
    testbooking_date=models.DateField(auto_now_add=True)      
    testbooking_status=models.IntegerField(default=0)  
    testbooking_amount=models.CharField(max_length=50,null=True)  
    testbooking_user=models.ForeignKey(tbl_user,on_delete=models.CASCADE)  
    testbooking_lab=models.ForeignKey(tbl_lab,on_delete=models.CASCADE)
    testbooking_labtechnician=models.ForeignKey(tbl_labtechnician,on_delete=models.CASCADE,null=True)  
    testbooking_type=models.CharField(max_length=50)
    testbooking_preferred_date = models.DateField(null=True, blank=True)
    testbooking_time_from = models.TimeField(null=True, blank=True)
    testbooking_time_to = models.TimeField(null=True, blank=True)
    payment_method = models.CharField(max_length=20, null=True, blank=True)
    payment_mode = models.CharField(max_length=20, null=True, blank=True)
    payment_status = models.IntegerField(default=0)

class tbl_testbookingbody(models.Model):
    testbookingbody_status=models.IntegerField(default=0)        
    testbookingbody_file=models.CharField(max_length=50,null=True)  
    testbookingbody_testbooking=models.ForeignKey(tbl_testbooking,on_delete=models.CASCADE,related_name='booking_tests') 
    testbookingbody_family_member =  models.ForeignKey(tbl_familymember,on_delete=models.CASCADE,null=True)
    testbookingbody_user =  models.ForeignKey(tbl_user,on_delete=models.CASCADE,null=True)

class tbl_subtestboooking(models.Model):
    subtestboooking_labtests=models.ForeignKey(tbl_labtests,on_delete=models.CASCADE,null=True)
    subtestboooking_labsubtests=models.ForeignKey(tbl_subtest,on_delete=models.CASCADE,null=True)

    testbookingbody=models.ForeignKey(tbl_testbookingbody,on_delete=models.CASCADE,null=True)
    subtestboooking_status = models.IntegerField(default=0)

class tbl_complaint(models.Model):
    complaint_title=models.CharField(max_length=50)
    complaint_content=models.CharField(max_length=300)
    complaint_status=models.IntegerField(default=0)
    complaint_reply=models.CharField(max_length=80)
    complaint_date=models.DateField(auto_now_add=True)
    complaint_user=models.ForeignKey(tbl_user, on_delete=models.CASCADE)

class tbl_feedback(models.Model):
    feedback_content=models.CharField(max_length=300)
    feedback_user=models.ForeignKey(tbl_user, on_delete=models.CASCADE)    

class tbl_labcomplaint(models.Model):
    labcomplaint_title=models.CharField(max_length=50)
    labcomplaint_content=models.CharField(max_length=300)
    labcomplaint_status=models.IntegerField(default=0)
    labcomplaint_reply=models.CharField(max_length=80)
    labcomplaint_date=models.DateField(auto_now_add=True)
    labcomplaint_user=models.ForeignKey(tbl_user, on_delete=models.CASCADE,null=True) 
    labcomplaint_lab=models.ForeignKey(tbl_lab, on_delete=models.CASCADE,null=True)  

class tbl_rating(models.Model):
    rating_data=models.IntegerField()
    user=models.ForeignKey(tbl_user,on_delete=models.CASCADE)
    user_review=models.CharField(max_length=500)
    lab=models.ForeignKey(tbl_lab,on_delete=models.CASCADE)
    datetime=models.DateTimeField(auto_now_add=True)


    

    

    
    
