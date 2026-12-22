from django.urls import path

from . import views

app_name = "enquiries"

urlpatterns = [
    path("", views.home, name="home"),
    path("signup/", views.signup, name="signup"),
    path("contact/", views.contact, name="contact"),
    path("submit-demo/", views.submit_demo_enquiry, name="submit_demo"),
    path("api/enquiries/", views.enquiries_api, name="api_enquiries"),
    path("api/contact-enquiries/", views.contact_enquiries_api, name="api_contact_enquiries"),
    path("api/signups/", views.signups_api, name="api_signups"),
]
