"""
URL configuration for dropbox_sign_project project.
"""
from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "Dropbox Sign Clone Admin"
admin.site.site_title = "Dropbox Sign Admin"
admin.site.index_title = "Demo Enquiries Management"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("enquiries.urls")),
]
