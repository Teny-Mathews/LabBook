from django.urls import path
from Guest import views
app_name='Guest'
urlpatterns = [

    path("UserRegistration/",views.UserRegistration,name="UserRegistration"),
    path('Ajaxplace/',views.Ajaxplace,name="Ajaxplace"),
    path("Login/",views.Login,name="Login"),
    path("LabRegistration/",views.LabRegistration,name="LabRegistration"),
    path("Index/",views.Index,name="Index"),

    path('forgotpassword/',views.forgotpassword,name="forgotpassword"),
    path('otp/',views.otp,name="otp"),
    path('newpass/',views.newpass,name="newpass"),
   
]
