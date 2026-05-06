from django.shortcuts import render,redirect
from Admin.models import *
from Guest.models import *
from User.models import *
from Lab.models import *
# Create your views here.


def District(request):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    districtData=tbl_district.objects.all()
    if request.method == "POST":
        district=request.POST.get('txt_district')
        tbl_district.objects.create(district_name=district)
        return render(request,'Admin/District.html',{'msg':"Inserted"})
    else:
        return render(request,'Admin/District.html',{'districtData':districtData})

def deleteDistrict(request,did):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    tbl_district.objects.get(id=did).delete()
    return render(request,'Admin/District.html',{'msg':"Deleted"})

def editDistrict(request,eid):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    editdata=tbl_district.objects.get(id=eid)
    if request.method == "POST":
        district=request.POST.get('txt_district')
        editdata.district_name=district
        editdata.save()
        return render(request,'Admin/District.html',{'msg':"updated"})
    return render(request,'Admin/District.html',{'editdata':editdata})
    


def TestCategory(request):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    categoryData=tbl_testcategory.objects.all()
    if request.method == "POST":
        category=request.POST.get('txt_category')
        tbl_testcategory.objects.create(category_name=category)
        return render(request,'Admin/TestCategory.html',{'msg':"Inserted"})
    else:    
        return render(request,'Admin/TestCategory.html',{'categoryData':categoryData})

def deleteTestCategory(request,did):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    tbl_testcategory.objects.get(id=did).delete()
    return render(request,'Admin/TestCategory.html',{'msg':"Deleted"})  

def editTestCategory(request,eid):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    editdata=tbl_testcategory.objects.get(id=eid)
    if request.method == "POST":
        category=request.POST.get('txt_category')
        editdata.category_name=category
        editdata.save()
        return render(request,'Admin/TestCategory.html',{'msg':"updated"})
    return render(request,'Admin/TestCategory.html',{'editdata':editdata})          

def AdminRegistration(request):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    adminData=tbl_adminregistration.objects.all()
    if request.method == "POST":
        name=request.POST.get('txt_name')
        email=request.POST.get('txt_email')
        password=request.POST.get('txt_password')
        tbl_adminregistration.objects.create(admin_name=name,admin_email=email,admin_password=password)
        return render(request,'Admin/AdminRegistration.html',{'msg':"Inserted"})
    else:    
        return render(request,'Admin/AdminRegistration.html',{'adminData':adminData})

def deleteAdminRegistration(request,did):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    tbl_adminregistration.objects.get(id=did).delete()
    return render(request,'Admin/AdminRegistration.html',{'msg':"Deleted"})  

def editAdminRegistration(request,eid):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    editdata=tbl_adminregistration.objects.get(id=eid)
    if request.method == "POST":
        name=request.POST.get('txt_name')
        email=request.POST.get('txt_email') 
        password=request.POST.get('txt_password') 
        editdata.admin_name=name
        editdata.admin_email=email
        editdata.admin_password=password
        editdata.save()
        return render(request,'Admin/AdminRegistration.html',{'msg':"updated"})
    return render(request,'Admin/AdminRegistration.html',{'editdata':editdata})        

     
def Place(request):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    PlaceData=tbl_place.objects.all()
    dis=tbl_district.objects.all()
    if request.method == "POST":
        place=request.POST.get('txt_place')
        district=tbl_district.objects.get(id=request.POST.get('sel_district'))
        tbl_place.objects.create(place_name=place,district=district)
        return render(request,'Admin/Place.html',{'msg':"Inserted"})
    else:    
        return render(request,'Admin/Place.html',{'placeData':PlaceData,'district':dis})

def deletePlace(request,did):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    tbl_place.objects.get(id=did).delete()
    return render(request,'Admin/Place.html',{'msg':"Deleted"})  
           
def editPlace(request,eid):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    dis=tbl_district.objects.all()
    editdata=tbl_place.objects.get(id=eid)
    if request.method == "POST":
        place=request.POST.get('txt_place')
        editdata.district=tbl_district.objects.get(id=request.POST.get('sel_district'))
        editdata.place_name=place
        editdata.save()
        return render(request,'Admin/Place.html',{'msg':"updated"})
    return render(request,'Admin/Place.html',{'editdata':editdata,'district':dis}) 

def TestSubcategory(request):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    SubcategoryData=tbl_testsubcategory.objects.all()
    cat=tbl_testcategory.objects.all()
    if request.method == "POST":
        subcategory=request.POST.get('txt_subcategory')
        category=tbl_testcategory.objects.get(id=request.POST.get('sel_category'))
        tbl_testsubcategory.objects.create(subcategory_name=subcategory,category=category)
        return render(request,'Admin/TestSubcategory.html',{'msg':"Inserted"})
    else:    
        return render(request,'Admin/TestSubcategory.html',{'SubcategoryData':SubcategoryData,'category':cat})    

def deleteTestSubcategory(request,did):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    tbl_testsubcategory.objects.get(id=did).delete()
    return render(request,'Admin/TestSubcategory.html',{'msg':"Deleted"})  

def editTestSubcategory(request,eid):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    cat=tbl_testcategory.objects.all()
    editdata=tbl_testsubcategory.objects.get(id=eid)
    if request.method == "POST":
        subcategory=request.POST.get('txt_subcategory')
        editdata.category=tbl_testcategory.objects.get(id=request.POST.get('sel_category'))
        editdata.subcategory_name=subcategory
        editdata.save()
        return render(request,'Admin/TestSubcategory.html',{'msg':"updated"})
    return render(request,'Admin/TestSubcategory.html',{'editdata':editdata,'category':cat})    


def HomePage(request):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    # 1. Fetching the raw counts from your database
    user_count = tbl_user.objects.count()
    lab_count = tbl_lab.objects.count()
    approved_count = tbl_lab.objects.filter(lab_status=1).count()
    booking_count = tbl_testbooking.objects.count()
    
    # 2. Calculate Lab Approval Rate (for the Total Labs progress bar)
    approval_rate = (approved_count / lab_count * 100) if lab_count > 0 else 0
    
    # 3. Calculate Booking Ratio (percentage of users who have booked)
    # Using float to ensure precision, then rounding to 1 decimal place
    b_ratio = (booking_count / user_count * 100) if user_count > 0 else 0
    
    # 4. Prepare the context for the template
    context = {
        'total_users': user_count,
        'total_labs': lab_count,
        'approved_labs': approved_count,
        'total_bookings': booking_count,
        'approval_rate': round(approval_rate, 1),
        'booking_ratio': round(b_ratio, 1),
    }
    
    return render(request, 'Admin/HomePage.html', context)

def UserList(request):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    userdata=tbl_user.objects.all()
    return render(request,'Admin/UserList.html',{'userdata':userdata})  
         
    
def LabList(request):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    labdata=tbl_lab.objects.all()
    return render(request,'Admin/LabList.html',{'labdata':labdata}) 

def acceptlab(request,aid):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    acceptdata=tbl_lab.objects.get(id=aid)
    acceptdata.lab_status='1'   
    acceptdata.save()
    return render(request,'Admin/LabList.html',{'msg':"Accepted"}) 

def rejectlab(request,rid):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    rejectdata=tbl_lab.objects.get(id=rid)
    rejectdata.lab_status='2'
    rejectdata.save()
    return render(request,'Admin/LabList.html',{'msg':"Rejected"})  
 
def AddTest(request):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    testdata=tbl_test.objects.all()
    testcategory=tbl_testcategory.objects.all()
    if request.method == "POST":
        name=request.POST.get('txt_name')
        details=request.POST.get('txt_details')
        duration=request.POST.get('txt_duration')
        testsubcategory=tbl_testsubcategory.objects.get(id=request.POST.get('sel_testsubcategory'))
        tbl_test.objects.create(test_name=name,test_details=details,test_duration=duration,test_subcategory=testsubcategory)
        return render(request,'Admin/AddTest.html',{'msg':"Inserted"})  
    else:  
        return render(request,"Admin/AddTest.html",{'testcategory':testcategory,'testdata':testdata}) 
    
def deleteAddTest(request,did):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    tbl_test.objects.get(id=did).delete()
    return render(request,'Admin/AddTest.html',{'msg':"Deleted"})   

def AddSubTest(request):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    testdata = tbl_test.objects.all()
    subtestdata = tbl_subtest.objects.all()
    if request.method == "POST":
        test = tbl_test.objects.get(id=request.POST.get('sel_test'))
        subtest = request.POST.get('txt_subtest')
        tbl_subtest.objects.create(subtest_test=test,subtest_name=subtest)
        return render(request, 'Admin/AddSubTest.html', {'msg': 'Inserted'})
    return render(request, 'Admin/AddSubTest.html', {'testdata': testdata,'subtestdata': subtestdata})

def deleteAddSubTest(request, did):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    tbl_subtest.objects.get(id=did).delete()
    return render(request, 'Admin/AddSubTest.html', {'msg': 'Deleted'})



def ajaxsubcategory(request):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    testsubcategory=tbl_testsubcategory.objects.filter(category=request.GET.get("categoryId"))
    return render(request,"Admin/AjaxSubCategory.html",{'data':testsubcategory})  

def ViewComplaint(request):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    complaintData=tbl_complaint.objects.all()
    return render(request,'Admin/ViewComplaint.html',{'complaintData':complaintData})   

def Reply(request,id):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    complaintData=tbl_complaint.objects.get(id=id)
    if request.method == "POST":
        reply=request.POST.get('txt_reply')
        complaintData.complaint_reply=reply
        complaintData.save()
        return render(request,"Admin/Reply.html",{'msg':'Submitted'})
    else:
        return render(request,"Admin/Reply.html",{'complaintData':complaintData}) 
    
def ViewFeedback(request):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    feedbackData=tbl_feedback.objects.all()
    return render(request,'Admin/ViewFeedback.html',{'feedbackData':feedbackData})      


def logout(request):
    if 'aid' not in request.session:
        return redirect('Guest:login')
    del  request.session['aid']
    return redirect('Guest:Login')


    


