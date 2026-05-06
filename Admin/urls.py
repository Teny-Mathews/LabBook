from django.urls import path
from Admin import views
app_name='Admin'
urlpatterns = [

    path("District/",views.District,name="District"),
    path("deleteDistrict/<int:did>",views.deleteDistrict,name="deleteDistrict"),
    path('editDistrict/<int:eid>',views.editDistrict,name="editDistrict"),
    

    path("TestCategory/",views.TestCategory,name="TestCategory"),
    path("deleteTestCategory/<int:did>",views.deleteTestCategory,name="deleteTestCategory"),
    path('editTestCategory/<int:eid>',views.editTestCategory,name="editTestCategory"),

    path("AdminRegistration/",views.AdminRegistration,name="AdminRegistration"),
    path("deleteAdminRegistration/<int:did>",views.deleteAdminRegistration,name="deleteAdminRegistration"),
    path('editAdminRegistration/<int:eid>',views.editAdminRegistration,name="editAdminRegistration"),

    path("Place/",views.Place,name="Place"),
    path("deletePlace/<int:did>",views.deletePlace,name="deletePlace"),
    path('editPlace/<int:eid>',views.editPlace,name="editPlace"),
    
    path("TestSubcategory/",views.TestSubcategory,name="TestSubcategory"),
    path("deleteTestSubcategory/<int:did>",views.deleteTestSubcategory,name="deleteTestSubcategory"),
    path('editTestSubcategory/<int:eid>',views.editTestSubcategory,name="editTestSubcategory"),
    
    path("HomePage/",views.HomePage,name="HomePage"),

    path("UserList/",views.UserList,name="UserList"),

    path("LabList/",views.LabList,name="LabList"),
    path("acceptlab/<int:aid>",views.acceptlab,name="acceptlab"),
    path('rejectlab/<int:rid>',views.rejectlab,name="rejectlab"),

    path("AddTest/",views.AddTest,name="AddTest"),
    path("deleteAddTest/<int:did>",views.deleteAddTest,name="deleteAddTest"),

    path("AddSubTest/",views.AddSubTest,name="AddSubTest"),
    path("deleteAddSubTest/<int:did>",views.deleteAddSubTest,name="deleteAddSubTest"),
    

    path("ajaxsubcategory/",views.ajaxsubcategory,name="ajaxsubcategory"),

    path("ViewComplaint/",views.ViewComplaint,name="ViewComplaint"),


    path("Reply/<int:id>",views.Reply,name="Reply"),

    path("ViewFeedback/",views.ViewFeedback,name="ViewFeedback"),

    path("logout/",views.logout,name="logout"),

    


   



    
]

