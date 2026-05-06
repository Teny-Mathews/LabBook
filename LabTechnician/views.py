from django.shortcuts import render,redirect
from Guest.models import *
from Lab.models import *
from User.models import *
from LabTechnician.models import *
# Create your views here.

def HomePage(request):
    if 'tid' not in request.session:
        return redirect('Guest:login')
    return render(request,'LabTechnician/HomePage.html')

def MyProfile(request):
    if 'tid' not in request.session:
        return redirect('Guest:login')
    techidata=tbl_labtechnician.objects.get(id=request.session['tid'])
    
    return render(request,'LabTechnician/MyProfile.html',{'techidata':techidata})    

def EditProfile(request):
    if 'tid' not in request.session:
        return redirect('Guest:login')
    editData=tbl_labtechnician.objects.get(id=request.session['tid'])
    if request.method=='POST':
        name=request.POST.get('txt_name')
        email=request.POST.get('txt_email')
        contact=request.POST.get('txt_contact')
        address=request.POST.get('txt_address')
        editData.labtechnician_name=name
        editData.labtechnician_email=email
        editData._labtechnician=contact
        editData.labtechnician_address=address
        editData.save()
        return render(request,'LabTechnician/EditProfile.html',{'msg':"updated"})
    else:
        return render(request,'LabTechnician/EditProfile.html',{'editData':editData})

def ChangePassword(request):
    if 'tid' not in request.session:
        return redirect('Guest:login')
    return render(request,'LabTechnician/ChangePassword.html')    

def ChangePassword(request):
    if 'tid' not in request.session:
        return redirect('Guest:login') 
    editData=tbl_labtechnician.objects.get(id=request.session['tid'])
    if request.method=='POST':
        oldpassword=request.POST.get('psd_oldpassword') 
        newpassword=request.POST.get('psd_newpassword')
        retypepassword=request.POST.get('psd_retypepassword')
        
        if oldpassword==editData.labtechnician_password:
            if newpassword==retypepassword:
                editData.labtechnician_password=newpassword
                editData.save()
                return render(request,'LabTechnician/ChangePassword.html',{'msg':"Password Updated"}) 
            else:
                return render(request,'LabTechnician/ChangePassword.html',{'msg':"Not Matching"}) 
        else:
            return render(request,'LabTechnicianuser/ChangePassword.html',{'msg':"Not Matching"})   
    else:
        return render(request,'LabTechnician/ChangePassword.html',{'editData':editData}) 
    
def ViewBooking(request):
    if 'tid' not in request.session:
        return redirect('Guest:login')
    bookingdata=tbl_testbooking.objects.filter(testbooking_labtechnician=request.session['tid']).order_by('-id')
    for i in bookingdata:
        i.tests = set(tbl_test.objects.filter(tbl_subtest__tbl_subtestboooking__testbookingbody__testbookingbody_testbooking=i.id))
    return render(request,'LabTechnician/ViewBooking.html',{'bookingdata':bookingdata})


def MarkPaid(request, bid):
    if 'tid' not in request.session:
        return redirect('Guest:login')

    booking = tbl_testbooking.objects.get(id=bid)
    booking.payment_status = 1
    booking.save()

    return redirect('LabTechnician:ViewBooking')


def Complete(request,id):
    if 'tid' not in request.session:
        return redirect('Guest:login')
    Complete=tbl_testbooking.objects.get(id=id)
    Complete.testbooking_status=3
    Complete.save()
    return render(request,'LabTechnician/ViewBooking.html',{'msg':"Test Completed"}) 


def SampleCollected(request,id):
    if 'tid' not in request.session:
        return redirect('Guest:login')
    Complete=tbl_testbooking.objects.get(id=id)
    Complete.testbooking_status=2
    Complete.save()
    return render(request,'LabTechnician/ViewBooking.html',{'msg':"Sample Collected"}) 


def AddReport(request, id):
    if 'tid' not in request.session:
        return redirect('Guest:login')
    tech = tbl_labtechnician.objects.get(id=request.session['tid'])
    booking = tbl_testbooking.objects.get(id=id)
    all_reports = tbl_report.objects.filter(tech_id=tech)

    if request.method == "POST":
        title = request.POST.get('txt_title')
        description = request.POST.get('txt_description')
        report_file = request.FILES.get('file_report')
        tbl_report.objects.create(
            report_title=title,
            report_des=description,
            report_file=report_file,
            tech_id=tech,
            user_id=booking.testbooking_user,
            report_status=0
        )
        all_reports = tbl_report.objects.filter(tech_id=tech)
        
        return render(request, 'LabTechnician/AddReport.html', {
            'msg': "Report Uploaded",
            'id': id,
            'reports': all_reports,
            'booking': booking
        })

    return render(request, 'LabTechnician/AddReport.html', {
        'id': id, 
        'reports': all_reports,
        'booking': booking
    })
def logout(request):
    if 'tid' not in request.session:
        return redirect('Guest:login')
    del  request.session['tid']
    return redirect('Guest:Login')

