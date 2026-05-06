from django.urls import path
from Lab import views
app_name='Lab'
urlpatterns = [

    path("HomePage/",views.HomePage,name="HomePage"),

    path("MyProfile/",views.MyProfile,name="MyProfile"),
    
    path("EditProfile/",views.EditProfile,name="EditProfile"),
    
    path("ChangePassword/",views.ChangePassword,name="ChangePassword"),

    path("LabTechnicianRegistration/",views.LabTechnicianRegistration,name="LabTechnicianRegistration"),
    path("deleteLabTechnicianRegistration/<int:did>/",views.deleteLabTechnicianRegistration,name="deleteLabTechnicianRegistration"),

    path("LabTests/",views.LabTests,name="LabTests"),
    path("deleteLabTests/<int:did>",views.deleteLabTests,name="deleteLabTests"),
    path("editLabTests/<int:eid>",views.editLabTests,name="editLabTests"),

    path("ViewLabComplaint/",views.ViewLabComplaint,name="ViewLabComplaint"),

    path("Reply/<int:id>",views.Reply,name="Reply"),

    path("ViewBooking/",views.ViewBooking,name="ViewBooking"),

    path("AssignTechnician/<int:bid>",views.AssignTechnician,name="AssignTechnician"),

    path("Ajaxtest/",views.Ajaxtest,name="Ajaxtest"),

    path("ViewReport/", views.ViewReport, name="ViewReport"),
    path("VerifyReport/<int:did>", views.VerifyReport, name="VerifyReport"),

    path("ViewRating/",views.ViewRating,name="ViewRating"),

    path("MarkPaid/<int:bid>",views.MarkPaid,name="MarkPaid"),

    path("logout/",views.logout,name="logout"),
    path("ajaxtestdetails/",views.ajaxtestdetails,name="ajaxtestdetails"),



     
]
