from django.urls import path
from User import views
app_name='User'
urlpatterns = [

    path("HomePage/",views.HomePage,name="HomePage"),
    path("MyProfile/",views.MyProfile,name="MyProfile"),
    path("EditProfile/",views.EditProfile,name="EditProfile"),
    path("ChangePassword/",views.ChangePassword,name="ChangePassword"),
    path("ViewLabs/",views.ViewLabs,name="ViewLabs"),
    path("ViewTests/<int:lid>",views.ViewTests,name="ViewTests"),
    path("AjaxLab/",views.AjaxLab,name="AjaxLab"),
    path("Booking/<int:bid>/",views.Booking,name="Booking"),
    path("Complaint/",views.Complaint,name="Complaint"),
    path("deleteComplaint/<int:did>",views.deleteComplaint,name="deleteComplaint"),
    path("Feedback/",views.Feedback,name="Feedback"),
    path("deleteFeedback/<int:did>",views.deleteFeedback,name="deleteFeedback"),
    path("LabComplaint/",views.LabComplaint,name="LabComplaint"),
    path("MyBooking/",views.MyBooking,name="MyBooking"),
    path("deleteLabComplaint/<int:did>",views.deleteLabComplaint,name="deleteLabComplaint"),
    path("FamilyMember/",views.FamilyMember,name="FamilyMember"),
    path("deleteFamilyMember/<int:did>",views.deleteFamilyMember,name="deleteFamilyMember"),
    path("ProfileType/",views.ProfileType,name="ProfileType"),
    path("ajaxlattest/",views.ajaxlattest,name="ajaxlattest"),

    path('AjaxTests/', views.AjaxTests, name='AjaxTests'),
    path('AjaxSubTests/', views.AjaxSubTests, name='AjaxSubTests'),

    path("MyReport/", views.MyReport, name="MyReport"),
    path('PaymentPage/<int:bid>/', views.PaymentPage, name='PaymentPage'),

    path("logout/",views.logout,name="logout"),
    path('rating/<int:mid>',views.rating,name="rating"),  
    path('ajaxstar/',views.ajaxstar,name="ajaxstar"),
    path('starrating/',views.starrating,name="starrating"),
 

]