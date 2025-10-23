"""firstproject URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from myapp import views

urlpatterns = [
        path("loginpage_get/",views.loginpage_get),
        path("loginpage_post/",views.loginpage_post),
        path("addpolice_get/",views.addpolice_get),
        path("addpolice_post/",views.addpolice_post),
        path("viewpolice_get/",views.viewpolice_get),
        path("editpolice_get/<id>",views.editpolice_get),
        path("editpolice_post/",views.editpolice_post),
        path("deletepolice_get/<id>",views.deletepolice_get),
        path("add_authority_get/",views.add_authority_get),
        path("add_authority_post/",views.add_authority_post),
        path("view_authority_get/",views.view_authority_get),
        path("delete_authority_get/<id>",views.delete_authority_get),
        path("edit_authority_get/<id>",views.edit_authority_get),
        path("edit_authority_post/",views.edit_authority_post),


        path("adminpassword_get/",views.adminpassword_get),
        path("adminpassword_post/",views.adminpassword_post),

        path("adm_view_complaint/",views.adm_view_complaint),
        path("send_reply/<id>",views.send_reply),
        path("send_reply_post/",views.send_reply_post),

        path("policechangepassword_get/",views.policechangepassword_get),
        path("policechangepassword_post/",views.policechangepassword_post),
        path("viewcriminals_admin_get/",views.viewcriminals_admin_get),
        path("viewcriminals_police_get/",views.viewcriminals_police_get),
        path("addcriminal_get/",views.addcriminal_get),
        path("addcriminal_post/",views.addcriminal_post),
        path("policehome_get/",views.policehome_get),
        path("viewcriminaldetection_get/",views.viewcriminaldetection_get),
        path("viewobjectdetection_get/",views.viewobjectdetection_get),
        path("viewcriminaldetectionpolice_get/",views.viewcriminaldetectionpolice_get),
        path("policeH_get/",views.policeH_get),
        path("adminindex_get/",views.adminindex_get),
        path("policeindex_get/",views.policeindex_get),



        path("authority_home/",views.authority_home),
        path("authority_add_criminal_get/",views.authority_add_criminal_get),
        path("authority_add_criminal_post/",views.authority_add_criminal_post),
        path("authority_view_criminals_get/",views.authority_view_criminals_get),
        path("authority_delete_criminal_get/<id>",views.authority_delete_criminal_get),
        path("authority_edit_criminal_get/<id>",views.authority_edit_criminal_get),
        path("authority_edit_criminal_post/",views.authority_edit_criminal_post),

        path("authority_change_password_get/",views.authority_change_password_get),
        path("authority_change_password_post/",views.authority_change_password_post),
        path("view_policedetails_get/",views.view_policedetails_get),
        path("view_police_complaint_get/",views.view_police_complaint_get),
        path("send_reply_police_get/",views.send_reply_police_get),
        path("send_reply_police_post/",views.send_reply_police_post),
        path("sendcomplaint_admin_get/",views.sendcomplaint_admin_get),
        path("sendcomplaint_admin_post/",views.sendcomplaint_admin_post),
        path("view_complaintreply_get/",views.view_complaintreply_get),
        path("authority_view_criminaldetection_get/",views.authority_view_criminaldetection_get),
        path("authority_view_objectdetection_get/",views.authority_view_objectdetection_get),
        path("authority_view_profile_get/",views.authority_view_profile_get),



        path("and_login_post/",views.and_login_post),
        path("and_profile/",views.and_profile),
        path("and_change_password/",views.and_change_password),
        path("and_criminal_view_noti/",views.and_criminal_view_noti),
        path("and_criminal_view_alerts/",views.and_criminal_view_alerts),
        path("and_send_complaint/",views.and_send_complaint),
        path("and_view_reply/",views.and_view_reply),




]
