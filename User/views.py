from django.shortcuts import render,redirect
from Guest.models import *
from Lab.models import *
from LabTechnician.models import *
from User.models import *
from django.http import JsonResponse
from datetime import datetime

# Create your views here.


def HomePage(request):
    if 'uid' not in request.session:
        return redirect('Guest:login')
    return render(request,'User/HomePage.html')

def MyProfile(request):
    if 'uid' not in request.session:
        return redirect('Guest:login')
    userData=tbl_user.objects.get(id=request.session['uid'])
    return render(request,'User/MyProfile.html',{'userData':userData})

def EditProfile(request):
    if 'uid' not in request.session:
        return redirect('Guest:login')
    editData=tbl_user.objects.get(id=request.session['uid'])
    if request.method=='POST':
        name=request.POST.get('txt_name')
        email=request.POST.get('txt_email')
        contact=request.POST.get('txt_contact')
        address=request.POST.get('txt_address')
        editData.user_name=name
        editData.user_email=email
        editData.user_contact=contact
        editData.user_address=address
        editData.save()
        return render(request,'User/EditProfile.html',{'msg':"updated"})
    else:
        return render(request,'User/EditProfile.html',{'editData':editData})

def ChangePassword(request): 
    if 'uid' not in request.session:
        return redirect('Guest:login')
    editData=tbl_user.objects.get(id=request.session['uid'])
    if request.method=='POST':
        oldpassword=request.POST.get('psd_oldpassword') 
        newpassword=request.POST.get('psd_newpassword')
        retypepassword=request.POST.get('psd_retypepassword')
        
        if oldpassword==editData.user_password:
            if newpassword==retypepassword:
                editData.user_password=newpassword
                editData.save()
                return render(request,'user/ChangePassword.html',{'msg':"Password Updated"}) 
            else:
                return render(request,'user/ChangePassword.html',{'msg':"Not Matching"}) 
        else:
            return render(request,'user/ChangePassword.html',{'msg':"Not Matching"})   
    else:
        return render(request,'User/ChangePassword.html',{'editData':editData})    
    
def ViewLabs(request):
    if 'uid' not in request.session:
        return redirect('Guest:login')
    district=tbl_district.objects.all()
    labData=tbl_lab.objects.filter(lab_status=1)
    return render(request,'User/ViewLabs.html',{'labData':labData,'district':district})  



# def ViewTests(request,lid):
#     lab=tbl_lab.objects.get(id=lid)
#     testcat=tbl_testcategory.objects.all()
#     labtests=tbl_labtests.objects.filter(labtests_lab=lab)
#     if request.method=="POST":
#         labtest_id=request.POST.get('sel_test')
#         subtests=request.POST.getlist('subtest')
#         if not labtest_id:
#             return render(request,'User/ViewTests.html',{'lab':lab,'testcat':testcat,'labtests':labtests,'msg':"Please select a test"})
#         if not subtests:
#             return render(request,'User/ViewTests.html',{'lab':lab,'testcat':testcat,'labtests':labtests,'msg':"Please select at least one subtest"})
#         request.session['selected_labtest']=labtest_id
#         request.session['selected_subtests']=subtests
#         return redirect('User:Booking',lid=lid)
#     return render(request,'User/ViewTests.html',{'lab':lab,'testcat':testcat,'labtests':labtests})


def ViewTests(request, lid):
    if 'uid' not in request.session:
        return redirect('Guest:login')
    lab = tbl_lab.objects.get(id=lid)
    testcat = tbl_testcategory.objects.all()
    labtests = tbl_labtests.objects.filter(labtests_lab=lab)
    user = tbl_user.objects.get(id=request.session['uid'])
    if request.method == "POST":
        labtest_id = request.POST.get('sel_test')
        subtests = request.POST.getlist('subtest')
        amount = request.POST.get("grnadtotal")
        booking = tbl_testbooking.objects.create(testbooking_user=user,testbooking_lab=lab,testbooking_amount=amount)
        bkbody = tbl_testbookingbody.objects.create(testbookingbody_testbooking=booking)
        for sub_id in subtests:
            subtest_obj = tbl_subtest.objects.get(id=sub_id)
            tbl_subtestboooking.objects.create(subtestboooking_labsubtests=subtest_obj,testbookingbody=bkbody)
        return redirect("User:Booking", booking.id)

    return render(request, 'User/ViewTests.html', {'lab': lab,'testcat': testcat,'labtests': labtests})


def Booking(request, bid):
    if 'uid' not in request.session:
        return redirect('Guest:login')
    booking = tbl_testbooking.objects.get(id=bid)
    userdata = tbl_user.objects.get(id=request.session['uid'])
    members = tbl_familymember.objects.filter(user=userdata)

    if request.method == "POST":

        booking.testbooking_type = request.POST.get('rad_type')
        booking.testbooking_preferred_date = request.POST.get('preferred_date')
        booking.testbooking_time_from = request.POST.get('time_from')
        booking.testbooking_time_to = request.POST.get('time_to')

        # ✅ PAYMENT DATA
        payment_method = request.POST.get('payment_method')
        payment_mode = request.POST.get('payment_mode')

        booking.payment_method = payment_method
        booking.payment_mode = payment_mode

        # ✅ Payment Status Logic
        if payment_method == "Cash":
            booking.payment_status = 0
            booking.save()
            redirect_page = "User:MyBooking"

        elif payment_method == "Online" and payment_mode == "Immediate":
            booking.payment_status = 0   # temporary until payment success
            booking.save()
            return redirect('User:PaymentPage', booking.id)

        else:
            booking.payment_status = 0
            booking.save()
            redirect_page = "User:MyBooking"

        # ✅ Patient Logic
        patient_type = request.POST.get('patient_type')
        bkbody = tbl_testbookingbody.objects.get(
            testbookingbody_testbooking=booking
        )

        if patient_type == "self":
            bkbody.testbookingbody_user = userdata
            bkbody.save()
        else:
            member_id = request.POST.get('members')
            if member_id:
                member = tbl_familymember.objects.get(id=member_id)
                bkbody.testbookingbody_family_member = member
                bkbody.save()

        return redirect(redirect_page)

    return render(request, 'User/Booking.html', {'memberData': members})

def PaymentPage(request, bid):
    if 'uid' not in request.session:
        return redirect('Guest:login')

    booking = tbl_testbooking.objects.get(id=bid)

    if request.method == "POST":
        booking.payment_method = "Online"
        booking.payment_status = 1   # ✅ Now marked as paid
        booking.save()

        return redirect('User:MyBooking')

    return render(request, 'User/PaymentPage.html', {'booking': booking})



def AjaxTests(request):
    if 'uid' not in request.session:
        return redirect('Guest:login')
    catid=request.GET.get('catid')
    labid=request.GET.get('labid')
    tests=tbl_labtests.objects.filter(labtests_lab=labid,test__test_subcategory__category=catid).values_list('test')
    tdata = tbl_test.objects.filter(id__in=tests)
    return render(request,"User/AjaxTest.html",{'tests':tdata})

def AjaxSubTests(request):
    if 'uid' not in request.session:
        return redirect('Guest:login')
    labtest_id=request.GET.get('testid')
    subtests=tbl_labtestsub.objects.filter(labtest__test=labtest_id)
    return render(request,"User/AjaxSubTests.html",{'subtests':subtests})


def Ajaxplace(request):
    if 'uid' not in request.session:
        return redirect('Guest:login')
    place=tbl_place.objects.filter(district=request.GET.get('disid'))
    return render(request,"Guest/Ajaxplace.html",{'data':place})  

def AjaxLab(request):
    if 'uid' not in request.session:
        return redirect('Guest:login')
    labData=tbl_lab.objects.filter(place=request.GET.get('disid'),lab_status=1)
    return render(request,"User/AjaxLab.html",{'data':labData})

# def Booking(request,lid):
#     userdata=tbl_user.objects.get(id=request.session['uid'])
#     lab=tbl_lab.objects.get(id=lid)
#     members=tbl_familymember.objects.filter(user=userdata)
#     labtest_id=request.session.get('selected_labtest')
#     selected_subtests=request.session.get('selected_subtests',[])
#     if request.method=='POST':
#         booking_type=request.POST.get('rad_type')
#         patient_type=request.POST.get('patient_type')
#         if not labtest_id:
#             return redirect('User:ViewTests',lid=lid)
#         if not booking_type:
#             return render(request,'User/Booking.html',{'memberData':members,'msg':"Select sample collection type"})
#         if not patient_type:
#             return render(request,'User/Booking.html',{'memberData':members,'msg':"Select patient type"})
#         try:
#             labtest=tbl_labtests.objects.get(id=labtest_id,labtests_lab=lab)
#             print(labtest)
#         except tbl_labtests.DoesNotExist:
#             print("Hi")
#             return redirect('User:ViewTests',lid=lid)
#         booking=tbl_testbooking.objects.create(
#             testbooking_type=booking_type,
#             testbooking_user=userdata,
#             testbooking_lab=lab,
#             testbooking_amount=labtest.labtests_amount
#         )
#         if patient_type=="self":
#             bookingbody=tbl_testbookingbody.objects.create(
#                 testbookingbody_testbooking=booking,
#                 testbookingbody_user=userdata
#             )
#             for sid in selected_subtests:
#                 tbl_subtestboooking.objects.create(
#                     subtestboooking_labtests=labtest,
#                     testbookingbody=bookingbody
#                 )
#         else:
#             selected_members=request.POST.getlist('members')
#             if not selected_members:
#                 booking.delete()
#                 return render(request,'User/Booking.html',{'memberData':members,'msg':"Select at least one member"})
#             for mid in selected_members:
#                 member=tbl_familymember.objects.get(id=mid,user=userdata)
#                 bookingbody=tbl_testbookingbody.objects.create(
#                     testbookingbody_testbooking=booking,
#                     testbookingbody_family_member=member
#                 )
#                 for sid in selected_subtests:
#                     tbl_subtestboooking.objects.create(
#                         subtestboooking_labtests=labtest,
#                         testbookingbody=bookingbody
#                     )
#         request.session.pop('selected_labtest',None)
#         request.session.pop('selected_subtests',None)
#         return render(request,'User/Booking.html',{'msg':"Booked Successfully",'memberData':members,'bookingId':booking.id})
#     return render(request,'User/Booking.html',{'memberData':members})

    
def Complaint(request):
    if 'uid' not in request.session:
        return redirect('Guest:login')
    userData=tbl_user.objects.get(id=request.session['uid'])
    complaintData=tbl_complaint.objects.all()
    if request.method == "POST":
        title=request.POST.get('txt_title')
        content=request.POST.get('txt_content')
        tbl_complaint.objects.create(complaint_title=title,complaint_content=content,complaint_user=userData)
        return render(request,"User/Complaint.html",{'msg':'Submitted'})
    return render(request,"User/Complaint.html",{'userData':userData,'complaintData':complaintData})  

def deleteComplaint(request,did):
    if 'uid' not in request.session:
        return redirect('Guest:login')
    tbl_complaint.objects.get(id=did).delete()
    return render(request,'User/Complaint.html',{'msg':"Deleted"})  

def Feedback(request):
    if 'uid' not in request.session:
        return redirect('Guest:login')
    userData=tbl_user.objects.get(id=request.session['uid'])
    feedbackData=tbl_feedback.objects.all()
    if request.method == "POST":
        content=request.POST.get('txt_content')
        tbl_feedback.objects.create(feedback_content=content,feedback_user=userData)
        return render(request,"User/Feedback.html",{'msg':'Submitted'})
    return render(request,"User/Feedback.html",{'userData':userData,'feedbackData':feedbackData}) 

def deleteFeedback(request,did):
    if 'uid' not in request.session:
        return redirect('Guest:login')
    tbl_feedback.objects.get(id=did).delete()
    return render(request,'User/Feedback.html',{'msg':"Deleted"})  

def LabComplaint(request):
    if 'uid' not in request.session:
        return redirect('Guest:login')
    userData=tbl_user.objects.get(id=request.session['uid'])
    labData=tbl_lab.objects.get(id=request.session['lid'])
    labcomplaintData=tbl_labcomplaint.objects.all()
    if request.method == "POST":
        title=request.POST.get('txt_title')
        content=request.POST.get('txt_content')
        tbl_labcomplaint.objects.create(labcomplaint_title=title,labcomplaint_content=content,labcomplaint_user=userData)
        return render(request,"User/LabComplaint.html",{'msg':'Submitted'})
    return render(request,"User/LabComplaint.html",{'userData':userData,'labcomplaintData':labcomplaintData,'labData':labData,})  

def deleteLabComplaint(request,did):
    if 'uid' not in request.session:
        return redirect('Guest:login')
    tbl_labcomplaint.objects.get(id=did).delete()
    return render(request,'User/LabComplaint.html',{'msg':"Deleted"})  

def MyBooking(request):
    if 'uid' not in request.session:
        return redirect('Guest:login')
    bookingdata=tbl_testbooking.objects.filter(testbooking_user=request.session['uid']).order_by('-id')
    for i in bookingdata:
        i.tests = set(tbl_test.objects.filter(tbl_subtest__tbl_subtestboooking__testbookingbody__testbookingbody_testbooking=i.id))
    return render(request,'User/MyBooking.html',{'bookingdata':bookingdata})

def FamilyMember(request):
    if 'uid' not in request.session:
        return redirect('Guest:login')
    userData=tbl_user.objects.get(id=request.session['uid'])
    memberData=tbl_familymember.objects.all()
    if request.method == "POST":
        name=request.POST.get('txt_name')
        gender=request.POST.get('rd_male')
        dob=request.POST.get('date_dob')
        contact=request.POST.get('txt_contact')
        tbl_familymember.objects.create(member_name=name,member_gender=gender,member_dob=dob,member_contact=contact,user=userData)
        return render(request,"User/FamilyMember.html",{'msg':'Submitted'})
    return render(request,"User/FamilyMember.html",{'userData':userData,'memberData':memberData})

def deleteFamilyMember(request,did):
    if 'uid' not in request.session:
        return redirect('Guest:login')
    tbl_familymember.objects.get(id=did).delete()
    return render(request,'User/FamilyMember.html',{'msg':"Deleted"}) 

def ProfileType(request):
    return render(request,'User/ProfileType.html')
    
def ajaxlattest(request):
    if 'uid' not in request.session:
        return redirect('Guest:login')
    tests = tbl_labtests.objects.filter(labtests_lab=request.GET.get('lab'),test=request.GET.get('test'))
    return render(request,"User/Ajaxtests.html",{"tests":tests})

def MyReport(request):
    if 'uid' not in request.session:
        return redirect('Guest:login')
    user_obj = tbl_user.objects.get(id=request.session['uid'])
    reports = tbl_report.objects.filter(user_id=user_obj, report_status=1).order_by('-id')
    return render(request, 'User/MyReport.html', {'reports': reports})

def logout(request):
    if 'uid' not in request.session:
        return redirect('Guest:login')
    del  request.session['uid']
    return redirect('Guest:Login')

def rating(request,mid):
    parray=[1,2,3,4,5]
    mid=mid
    # wdata=tbl_booking.objects.get(id=mid)
    
    counts=0
    counts=stardata=tbl_rating.objects.filter(lab=mid).count()
    if counts>0:
        res=0
        stardata=tbl_rating.objects.filter(lab=mid).order_by('-datetime')
        for i in stardata:
            res=res+i.rating_data
        avg=res//counts
        # print(avg)
        return render(request,"User/Rating.html",{'mid':mid,'data':stardata,'ar':parray,'avg':avg,'count':counts})
    else:
         return render(request,"User/Rating.html",{'mid':mid})

def ajaxstar(request):
    parray=[1,2,3,4,5]
    rating_data=request.GET.get('rating_data')
    
    user_review=request.GET.get('user_review')
    pid=request.GET.get('pid')
    # wdata=tbl_booking.objects.get(id=pid)
    tbl_rating.objects.create(user=tbl_user.objects.get(id=request.session['uid']),user_review=user_review,rating_data=rating_data,lab=tbl_lab.objects.get(id=pid))
    stardata=tbl_rating.objects.filter(lab=pid).order_by('-datetime')
    return render(request,"User/AjaxRating.html",{'data':stardata,'ar':parray})

def starrating(request):
    r_len = 0
    five = four = three = two = one = 0
    # cdata = tbl_booking.objects.get(id=request.GET.get("pdt"))
    rate = tbl_rating.objects.filter(lab=request.GET.get("pdt"))
    ratecount = tbl_rating.objects.filter(lab=request.GET.get("pdt")).count()
    for i in rate:
        if int(i.rating_data) == 5:
            five = five + 1
        elif int(i.rating_data) == 4:
            four = four + 1
        elif int(i.rating_data) == 3:
            three = three + 1
        elif int(i.rating_data) == 2:
            two = two + 1
        elif int(i.rating_data) == 1:
            one = one + 1
        else:
            five = four = three = two = one = 0
        # print(i.rating_data)
        # r_len = r_len + int(i.rating_data)
    # rlen = r_len // 5
    # print(rlen)
    result = {"five":five,"four":four,"three":three,"two":two,"one":one,"total_review":ratecount}
    return JsonResponse(result)