from django.contrib import admin

from .models import ContactEnquiry, DemoEnquiry, TrialSignup


@admin.register(DemoEnquiry)
class DemoEnquiryAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "first_name",
        "last_name",
        "email",
        "phone",
        "country",
        "potential_users",
        "created_at",
    )
    list_display_links = ("id", "first_name", "last_name")
    search_fields = ("first_name", "last_name", "email", "phone", "country", "message")
    list_filter = ("country", "potential_users", "created_at")
    readonly_fields = ("created_at",)
    ordering = ("-created_at",)
    fieldsets = (
        (
            "Contact Information",
            {
                "fields": ("first_name", "last_name", "email", "company", "phone"),
            },
        ),
        (
            "Enquiry Details",
            {
                "fields": ("country", "potential_users", "message"),
            },
        ),
        (
            "Metadata",
            {
                "fields": ("created_at",),
            },
        ),
    )


@admin.register(ContactEnquiry)
class ContactEnquiryAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "email", "phone_number", "created_at")
    list_display_links = ("id", "name")
    search_fields = ("name", "email", "phone_number", "message")
    list_filter = ("created_at",)
    readonly_fields = ("created_at",)
    ordering = ("-created_at",)


@admin.register(TrialSignup)
class TrialSignupAdmin(admin.ModelAdmin):
    list_display = ("id", "first_name", "surname", "email", "marketing_opt_in", "created_at")
    list_display_links = ("id", "first_name", "surname")
    search_fields = ("first_name", "surname", "email")
    list_filter = ("marketing_opt_in", "created_at")
    readonly_fields = ("created_at",)
    ordering = ("-created_at",)
