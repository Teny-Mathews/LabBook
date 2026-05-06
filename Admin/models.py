from django.db import models

# Create your models here.
class tbl_district(models.Model):
    district_name=models.CharField(max_length=50)

class tbl_testcategory(models.Model):
    category_name=models.CharField(max_length=50)   

class tbl_adminregistration(models.Model):
    admin_name=models.CharField(max_length=50)
    admin_email=models.CharField(max_length=50)
    admin_password=models.CharField(max_length=50)   

class tbl_place(models.Model):
    place_name=models.CharField(max_length=50)      
    district=models.ForeignKey(tbl_district,on_delete=models.CASCADE)

class tbl_testsubcategory(models.Model):
    subcategory_name=models.CharField(max_length=50)      
    category=models.ForeignKey(tbl_testcategory,on_delete=models.CASCADE)  

class tbl_test(models.Model):
    test_name=models.CharField(max_length=50)  
    test_details=models.CharField(max_length=50)     
    test_subcategory=models.ForeignKey(tbl_testsubcategory,on_delete=models.CASCADE)
    test_duration=models.CharField(max_length=50)   

class tbl_subtest(models.Model):
    subtest_name = models.CharField(max_length=100)
    subtest_test = models.ForeignKey(tbl_test, on_delete=models.CASCADE)



    
    


  


   

        

