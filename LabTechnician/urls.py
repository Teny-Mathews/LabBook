from django.urls import path
from LabTechnician import views
app_name='LabTechnician'
urlpatterns = [


    path("HomePage/",views.HomePage,name="HomePage"),
    path("MyProfile/",views.MyProfile,name="MyProfile"),
    path("EditProfile/",views.EditProfile,name="EditProfile"),
    path("ChangePassword/",views.ChangePassword,name="ChangePassword"),
    path("ViewBooking/",views.ViewBooking,name="ViewBooking"),
    path("MarkPaid/<int:bid>",views.MarkPaid,name="MarkPaid"),
    path("Complete/<int:id>",views.Complete,name="Complete"),
    path("SampleCollected/<int:id>",views.SampleCollected,name="SampleCollected"),
    path("AddReport/<int:id>",views.AddReport,name="AddReport"),
    path("logout/",views.logout,name="logout"),

]