from django.shortcuts import render,redirect
from Guest.models import *
from Lab.models import *
from LabTechnician.models import *
from User.models import *
from django.http import JsonResponse

# Create your views here.

def HomePage(request):
    if 'lid' not in request.session:
        return redirect('Guest:login')
    return render(request,'Lab/HomePage.html')

def MyProfile(request):
    if 'lid' not in request.session:
        return redirect('Guest:login')
    labData=tbl_lab.objects.get(id=request.session['lid'])
    return render(request,'Lab/MyProfile.html',{'labData':labData})

def EditProfile(request):
    if 'lid' not in request.session:
        return redirect('Guest:login')
    editData=tbl_lab.objects.get(id=request.session['lid'])
    if request.method=='POST':
        name=request.POST.get('txt_name')
        email=request.POST.get('txt_email')
        contact=request.POST.get('txt_contact')
        address=request.POST.get('txt_address')
        editData.lab_name=name
        editData.lab_email=email
        editData.lab_contact=contact
        editData.lab_address=address
        editData.save()
        return render(request,'Lab/EditProfile.html',{'msg':"updated"})
    else:
        return render(request,'Lab/EditProfile.html',{'editData':editData})

def ChangePassword(request): 
    if 'lid' not in request.session:
        return redirect('Guest:login')
    editData=tbl_lab.objects.get(id=request.session['lid'])
    if request.method=='POST':
        oldpassword=request.POST.get('psd_oldpassword') 
        newpassword=request.POST.get('psd_newpassword')
        retypepassword=request.POST.get('psd_retypepassword')
        
        if oldpassword==editData.lab_password:
            if newpassword==retypepassword:
                editData.lab_password=newpassword
                editData.save()
                return render(request,'Lab/ChangePassword.html',{'msg':"Password Updated"}) 
            else:
                return render(request,'Lab/ChangePassword.html',{'msg':"Not Matching"}) 
        else:
            return render(request,'Lab/ChangePassword.html',{'msg':"Not Matching"})   
    else:
        return render(request,'Lab/ChangePassword.html',{'editData':editData}) 
    

def LabTechnicianRegistration(request): 
    if 'lid' not in request.session:
        return redirect('Guest:login')
    return render(request,"Lab/LabTechnicianRegistration.html")    

def LabTechnicianRegistration(request):
    if 'lid' not in request.session:
        return redirect('Guest:login')
    LabData = tbl_lab.objects.get(id=request.session['lid'])
    district = tbl_district.objects.all()
    labtechnician = tbl_labtechnician.objects.filter(labtechnician_lab=LabData)
    if request.method == "POST":
        name = request.POST.get('txt_name')
        email = request.POST.get('txt_email')
        contact = request.POST.get('txt_contact')
        address = request.POST.get('txt_address')
        photo = request.FILES.get('file_photo')
        place = tbl_place.objects.get(id=request.POST.get('sel_place'))
        password = request.POST.get('psd_password')

        is_user = tbl_user.objects.filter(user_email=email).exists()
        is_tech = tbl_labtechnician.objects.filter(labtechnician_email=email).exists()
        is_lab = tbl_lab.objects.filter(lab_email=email).exists()

        if is_user or is_tech or is_lab:
            return render(request, "Lab/LabTechnicianRegistration.html", {'msg': 'email already exist', 'district': district, 'labtechnician': labtechnician, 'LabData': LabData})
        else:
            tbl_labtechnician.objects.create(labtechnician_name=name, labtechnician_email=email, labtechnician_contact=contact, labtechnician_address=address, labtechnician_photo=photo, place=place, labtechnician_password=password, labtechnician_lab=LabData)
            return render(request, "Lab/LabTechnicianRegistration.html", {'msg': 'Submitted', 'district': district, 'labtechnician': labtechnician, 'LabData': LabData})
    return render(request, "Lab/LabTechnicianRegistration.html", {'district': district, 'labtechnician': labtechnician, 'LabData': LabData})

def Ajaxplace(request):
    if 'lid' not in request.session:
        return redirect('Guest:login')
    place=tbl_place.objects.filter(district=request.GET.get('disid'))
    return render(request,"Guest/Ajaxplace.html",{'data':place})   

def deleteLabTechnicianRegistration(request,did):
    if 'lid' not in request.session:
        return redirect('Guest:login')
    tbl_labtechnician.objects.get(id=did).delete()
    return render(request,'Lab/LabTechnicianRegistration.html',{'msg':"Deleted"}) 

def LabTests(request):
    if 'lid' not in request.session:
        return redirect('Guest:login')
    lab = tbl_lab.objects.get(id=request.session['lid'])
    testsdata = tbl_labtests.objects.filter(labtests_lab=lab).values_list('test')
    tdata = tbl_test.objects.filter(id__in=testsdata)
    test = tbl_test.objects.all()
    subtest = tbl_subtest.objects.all()
    testcat = tbl_testcategory.objects.all()

    if request.method == "POST":
        amount = request.POST.get('txt_amount')
        testobj = tbl_test.objects.get(id=request.POST.get('sel_test'))
        labtest = tbl_labtests.objects.create(labtests_amount=amount,labtests_lab=lab,test=testobj)
        for i in request.POST.getlist('sel_subtest[]'):
            tbl_labtestsub.objects.create(labtest=tbl_labtests.objects.get(id=labtest.id),labtests_subtest=tbl_subtest.objects.get(id=i))
        return render(request,'Lab/LabTests.html',{'msg':"Inserted"})

    return render(request,'Lab/LabTests.html',{'testsdata': tdata,'test': test,'subtest': subtest,"testcat":testcat})

def ajaxtestdetails(request):
    if 'lid' not in request.session:
        return redirect('Guest:login')
    test = tbl_test.objects.filter(test_subcategory__category=request.GET.get("cid"))
    return JsonResponse({"test":list(test.values())})
    

def deleteLabTests(request, did):
    if 'lid' not in request.session:
        return redirect('Guest:login')
    tbl_labtests.objects.get(id=did).delete()
    return render(request,'Lab/LabTests.html',{'msg':"Deleted"})



def editLabTests(request, eid):
    if 'lid' not in request.session:
        return redirect('Guest:login')
    editdata = tbl_labtests.objects.get(id=eid)
    testsdata = tbl_labtests.objects.all()
    test = tbl_test.objects.all()
    subtest = tbl_subtest.objects.all()

    if request.method == "POST":
        editdata.labtests_test = tbl_test.objects.get(id=request.POST.get('sel_test'))
        editdata.labtests_subtest = tbl_subtest.objects.get(id=request.POST.get('sel_subtest'))
        editdata.labtests_amount = request.POST.get('txt_amount')
        editdata.save()
        return render(request,'Lab/LabTests.html',{'msg':"Updated"})

    return render(request,'Lab/LabTests.html',{'editdata': editdata,'testsdata': testsdata,'test': test,'subtest': subtest})



def ViewLabComplaint(request):
    if 'lid' not in request.session:
        return redirect('Guest:login')
    labcomplaintData=tbl_labcomplaint.objects.all()
    return render(request,'Lab/ViewLabComplaint.html',{'labcomplaintData':labcomplaintData})    

def Reply(request,id):
    if 'lid' not in request.session:
        return redirect('Guest:login')
    labcomplaintData=tbl_labcomplaint.objects.get(id=id)
    if request.method == "POST":
        reply=request.POST.get('txt_reply')
        labcomplaintData.labcomplaint_reply=reply
        labcomplaintData.save()
        return render(request,"Lab/Reply.html",{'msg':'Submitted'})
    else:
        return render(request,"Lab/Reply.html",{'labcomplaintData':labcomplaintData})    

def ViewBooking(request):
    if 'lid' not in request.session:
        return redirect('Guest:login')

    bookingdata = tbl_testbooking.objects.filter(
        testbooking_lab=request.session['lid']
    ).order_by('-id')

    for i in bookingdata:
        i.tests = set(
            tbl_test.objects.filter(
                tbl_subtest__tbl_subtestboooking__testbookingbody__testbookingbody_testbooking=i.id
            )
        )

    return render(request,'Lab/ViewBooking.html',{'bookingdata':bookingdata})  

def MarkPaid(request, bid):
    if 'lid' not in request.session:
        return redirect('Guest:login')

    booking = tbl_testbooking.objects.get(id=bid)
    booking.payment_status = 1
    booking.save()

    return redirect('Lab:ViewBooking')  


def AssignTechnician(request, bid):
    if 'lid' not in request.session:
        return redirect('Guest:login')

    bookingdata = tbl_testbooking.objects.get(id=bid)
    tech = tbl_labtechnician.objects.all()

    if request.method == "POST":
        technician_id = request.POST.get('sel_technician')
        technician = tbl_labtechnician.objects.get(id=technician_id)

        # ✅ Check if technician already assigned at same date & time
        conflict = tbl_testbooking.objects.filter(
            testbooking_labtechnician=technician,
            testbooking_preferred_date=bookingdata.testbooking_preferred_date,
            testbooking_time_from=bookingdata.testbooking_time_from,
            testbooking_time_to=bookingdata.testbooking_time_to
        ).exclude(testbooking_status=3)

        if conflict.exists():
            return render(request, 'Lab/AssignTechnician.html', {
                'technician': tech,
                'msg': "Technician is occupied for selected time"
            })

        bookingdata.testbooking_labtechnician = technician
        bookingdata.testbooking_status = 1
        bookingdata.save()

        return render(request, 'Lab/AssignTechnician.html', {
            'technician': tech,
            'msg': "Assigned Successfully"
        })

    return render(request, 'Lab/AssignTechnician.html', {
        'technician': tech
    })
    
def Ajaxtest(request):
    if 'lid' not in request.session:
        return redirect('Guest:login')
    labtests_subtest=tbl_subtest.objects.filter(subtest_test=request.GET.get('disid'))
    return render(request,"Lab/AjaxTest.html",{'subtest':labtests_subtest}) 

def ViewReport(request):
    if 'lid' not in request.session:
        return redirect('Guest:login')
    reports = tbl_report.objects.all()
    return render(request, 'Lab/ViewReport.html', {'reports': reports})

def VerifyReport(request, did):
    if 'lid' not in request.session:
        return redirect('Guest:login')
    report = tbl_report.objects.get(id=did)
    report.report_status = 1  
    report.save()
    return redirect("Lab:ViewReport")

def ViewRating(request):
    if 'lid' not in request.session:
        return redirect('Guest:login')
    return render(request,'Lab/ViewRating.html')

def logout(request):
    if 'lid' not in request.session:
        return redirect('Guest:login')
    del  request.session['lid']
    return redirect('Guest:Login')


