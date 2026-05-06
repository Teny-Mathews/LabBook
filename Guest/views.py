from django.shortcuts import render,redirect
from Admin.models import *
from Guest.models import *
from Lab.models import *
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
import random

# Create your views here.

def UserRegistration(request):
    district=tbl_district.objects.all()
    if request.method == "POST":
        name=request.POST.get('txt_name')
        email=request.POST.get('txt_email')
        contact=request.POST.get('txt_contact')
        address=request.POST.get('txt_address')
        gender=request.POST.get('rd_male')
        password=request.POST.get('psd_password')
        dob=request.POST.get('date_dob')
        place=tbl_place.objects.get(id=request.POST.get('sel_place'))
        photo=request.FILES.get('file_photo')
        
        is_user = tbl_user.objects.filter(user_email=email).exists()
        is_tech = tbl_labtechnician.objects.filter(labtechnician_email=email).exists()
        is_lab = tbl_lab.objects.filter(lab_email=email).exists()

        if is_user or is_tech or is_lab:
            return render(request,"Guest/UserRegistration.html",{'msg':'email already exist', 'district':district})
        else:
            tbl_user.objects.create(user_name=name,user_email=email,user_contact=contact,user_address=address,user_gender=gender,user_password=password,user_dob=dob,place=place,user_photo=photo)
            return render(request,"Guest/UserRegistration.html",{'msg':'Submitted', 'district':district})
    return render(request,"Guest/UserRegistration.html",{'district':district})

def Ajaxplace(request):
    place=tbl_place.objects.filter(district=request.GET.get('disid'))
    return render(request,"Guest/Ajaxplace.html",{'data':place})

def Login(request): 
    if request.method == "POST":  
        name=request.POST.get('txt_name')
        email=request.POST.get('txt_email')
        password=request.POST.get('psd_password')
        usercount=tbl_user.objects.filter(user_email=email,user_password=password).count()
        admincount=tbl_adminregistration.objects.filter(admin_email=email,admin_password=password).count()
        labcount=tbl_lab.objects.filter(lab_email=email,lab_password=password).count()
        labtechcount=tbl_labtechnician.objects.filter(labtechnician_email=email,labtechnician_password=password).count()
        if usercount>0:
            userdata=tbl_user.objects.get(user_email=email,user_password=password)
            request.session['uid']=userdata.id
            return redirect('User:HomePage') 
        elif admincount>0:
              admindata=tbl_adminregistration.objects.get(admin_email=email,admin_password=password)
              request.session['aid']=admindata.id
              return redirect('Admin:HomePage')
        elif labtechcount>0:
              labtechdata=tbl_labtechnician.objects.get(labtechnician_email=email,labtechnician_password=password)
              request.session['tid']=labtechdata.id
              return redirect('LabTechnician:HomePage') 
        elif labcount>0:
            labdata=tbl_lab.objects.get(lab_email=email,lab_password=password)
            if labdata.lab_status==0:
                return render (request,"Guest/Login.html",{'msg':"Verification Pending"})
            elif labdata.lab_status==2:
                return render (request,"Guest/Login.html",{'msg':"Verification Rejected"})
            else:
                request.session['lid']=labdata.id
                return redirect('Lab:HomePage')     
        else:
            return render (request,"Guest/Login.html",{'msg':"Invalid Login"})
        
    else:
        return render (request,"Guest/Login.html")

  

def LabRegistration(request):
    district=tbl_district.objects.all()
    if request.method == "POST":
        name=request.POST.get('txt_name')
        email=request.POST.get('txt_email')
        contact=request.POST.get('txt_contact')
        address=request.POST.get('txt_address')
        password=request.POST.get('psd_password')
        place=tbl_place.objects.get(id=request.POST.get('sel_place'))
        photo=request.FILES.get('file_photo')
        proof=request.FILES.get('file_photo')
        
        is_user = tbl_user.objects.filter(user_email=email).exists()
        is_tech = tbl_labtechnician.objects.filter(labtechnician_email=email).exists()
        is_lab = tbl_lab.objects.filter(lab_email=email).exists()

        if is_user or is_tech or is_lab:
            return render(request,"Guest/LabRegistration.html",{'msg':'email already exist', 'district':district})
        else:
            tbl_lab.objects.create(lab_name=name,lab_email=email,lab_contact=contact,lab_address=address,lab_password=password,place=place,lab_photo=photo,lab_proof=proof)
            return render(request,"Guest/LabRegistration.html",{'msg':'Submitted', 'district':district})
    return render(request,"Guest/LabRegistration.html",{'district':district})

def Ajaxplace(request):
    place=tbl_place.objects.filter(district=request.GET.get('disid'))
    return render(request,"Guest/Ajaxplace.html",{'data':place}) 

def Index(request):
    return render(request,"Guest/Index.html") 


def forgotpassword(request):
    if request.method == "POST":
        email = request.POST.get("txt_email")
        usercount=tbl_user.objects.filter(user_email=email).count()
        labcount=tbl_lab.objects.filter(lab_email=email).count()
        labtechcount=tbl_labtechnician.objects.filter(labtechnician_email=email).count()
        if usercount>0:
            user = tbl_user.objects.get(user_email=email)
            otp = random.randint(111111,999999)
            request.session["otp"] = otp
            request.session["fid"] = user.id
            send_mail(
                'Forgot password OTP', #subject
                "\rHello \r" + str(otp) +"\n This is the OTP to reset ur password.\n If you didn't ask to reset your password, you can ignore this email. \r\n Thanks. \r\n Your D MARKET team.",#body
                settings.EMAIL_HOST_USER,
                [email],
            )
            return render(request,"Guest/ForgotPassword.html",{"msg":email})
        elif labcount>0:
            user = tbl_lab.objects.get(lab_email=email)
            otp = random.randint(111111,999999)
            request.session["otp"] = otp
            request.session["fid"] = user.id
            send_mail(
                'Forgot password OTP', #subject
                "\rHello \r" + str(otp) +"\n This is the OTP to reset ur password.\n If you didn't ask to reset your password, you can ignore this email. \r\n Thanks. \r\n Your D MARKET team.",#body
                settings.EMAIL_HOST_USER,
                [email],
            )
            return render(request,"Guest/ForgotPassword.html",{"msg":email})
        elif labtechcount>0:
            user = tbl_labtechnician.objects.get(labtechnician_email=email)
            otp = random.randint(111111,999999)
            request.session["otp"] = otp
            request.session["fid"] = user.id
            send_mail(
                'Forgot password OTP', #subject
                "\rHello \r" + str(otp) +"\n This is the OTP to reset ur password.\n If you didn't ask to reset your password, you can ignore this email. \r\n Thanks. \r\n Your D MARKET team.",#body
                settings.EMAIL_HOST_USER,
                [email],
            )
            return render(request,"Guest/ForgotPassword.html",{"msg":email})

    else:
        return render(request,"Guest/ForgotPassword.html")

def otp(request):
    if request.method == "POST":
        inp_otp = int(request.POST.get("txt_otp"))
        if inp_otp == request.session["otp"]:
            return redirect("Guest:newpass")
        else:
            return render(request,"Guest/OTP.html",{"msg":"OTP Does not Matches..!!"})
    else:
        return render(request,"Guest/OTP.html")

def newpass(request):
    if request.method == "POST":
        user = tbl_user.objects.get(id=request.session["uid"])
        lab = tbl_lab.objects.get(id=request.session["lid"])
        tech = tbl_labtechnician.objects.get(id=request.session["tid"])
        if user:
            if request.POST.get("txt_new_pass") == request.POST.get("txt_con_pass"):
                user.user_password = request.POST.get("txt_con_pass")
                user.save()
                return render(request,"Guest/NewPassword.html",{"msg1":"Password Updated Sucessfully...."})
            else:
                return render(request,"Guest/NewPassword.html",{"msg":"Error in confirm password..!!!"})
    elif lab:
            if request.POST.get("txt_new_pass") == request.POST.get("txt_con_pass"):
                user.lab_password = request.POST.get("txt_con_pass")
                user.save()
                return render(request,"Guest/NewPassword.html",{"msg1":"Password Updated Sucessfully...."})
            else:
                return render(request,"Guest/NewPassword.html",{"msg":"Error in confirm password..!!!"})
    elif tech:
            if request.POST.get("txt_new_pass") == request.POST.get("txt_con_pass"):
                user.labtechnician_password = request.POST.get("txt_con_pass")
                user.save()
                return render(request,"Guest/NewPassword.html",{"msg1":"Password Updated Sucessfully...."})
            else:
                return render(request,"Guest/NewPassword.html",{"msg":"Error in confirm password..!!!"})
    
    else:
        return render(request,"Guest/NewPassword.html")

