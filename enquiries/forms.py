import re

from django import forms

from .models import COUNTRY_CHOICES, POTENTIAL_USERS_CHOICES, ContactEnquiry, DemoEnquiry, TrialSignup


class DemoEnquiryForm(forms.ModelForm):
    """Validates demo enquiry form submissions."""

    country = forms.ChoiceField(
        choices=COUNTRY_CHOICES,
        widget=forms.Select(attrs={"id": "id_country", "class": "form-control"}),
        error_messages={"required": "Please select your country."},
    )
    potential_users = forms.ChoiceField(
        choices=POTENTIAL_USERS_CHOICES,
        widget=forms.Select(attrs={"id": "id_potential_users", "class": "form-control"}),
        error_messages={"required": "Please select the number of potential users."},
    )

    class Meta:
        model = DemoEnquiry
        fields = [
            "first_name",
            "last_name",
            "email",
            "company",
            "phone",
            "country",
            "potential_users",
            "message",
        ]
        widgets = {
            "first_name": forms.TextInput(
                attrs={
                    "id": "id_first_name",
                    "class": "form-control",
                    "placeholder": "First name *",
                    "autocomplete": "given-name",
                }
            ),
            "last_name": forms.TextInput(
                attrs={
                    "id": "id_last_name",
                    "class": "form-control",
                    "placeholder": "Last name *",
                    "autocomplete": "family-name",
                }
            ),
            "email": forms.EmailInput(
                attrs={
                    "id": "id_email",
                    "class": "form-control",
                    "placeholder": "Work email *",
                    "autocomplete": "email",
                }
            ),
            "company": forms.TextInput(
                attrs={
                    "id": "id_company",
                    "class": "form-control",
                    "placeholder": "Company",
                    "autocomplete": "organization",
                }
            ),
            "phone": forms.TextInput(
                attrs={
                    "id": "id_phone",
                    "class": "form-control",
                    "placeholder": "Phone number *",
                    "type": "tel",
                    "autocomplete": "tel",
                }
            ),
            "message": forms.Textarea(
                attrs={
                    "id": "id_message",
                    "class": "form-control form-textarea",
                    "placeholder": "How can we help?",
                    "rows": 3,
                }
            ),
        }
        error_messages = {
            "first_name": {"required": "First name is required."},
            "last_name": {"required": "Last name is required."},
            "email": {
                "required": "Work email is required.",
                "invalid": "Please enter a valid work email address.",
            },
            "phone": {"required": "Phone number is required."},
            "message": {"required": "Please tell us how we can help."},
        }

    def clean_first_name(self):
        value = (self.cleaned_data.get("first_name") or "").strip()
        if len(value) < 2:
            raise forms.ValidationError("First name must be at least 2 characters.")
        return value

    def clean_last_name(self):
        value = (self.cleaned_data.get("last_name") or "").strip()
        if len(value) < 2:
            raise forms.ValidationError("Last name must be at least 2 characters.")
        return value

    def clean_phone(self):
        value = (self.cleaned_data.get("phone") or "").strip()
        if not re.fullmatch(r"[\d\s\+\-\(\)]{7,25}", value):
            raise forms.ValidationError("Please enter a valid phone number.")
        digits_only = re.sub(r"\D", "", value)
        if not (7 <= len(digits_only) <= 15):
            raise forms.ValidationError("Phone number must contain between 7 and 15 digits.")
        return value

    def clean_country(self):
        value = (self.cleaned_data.get("country") or "").strip()
        if not value:
            raise forms.ValidationError("Please select your country.")
        return value

    def clean_potential_users(self):
        value = (self.cleaned_data.get("potential_users") or "").strip()
        if not value:
            raise forms.ValidationError("Please select the number of potential users.")
        return value

    def clean_message(self):
        value = (self.cleaned_data.get("message") or "").strip()
        if len(value) < 10:
            raise forms.ValidationError("Please enter at least 10 characters so we can assist you.")
        return value


class ContactEnquiryForm(forms.ModelForm):
    """Validates basic business contact/enquiry form submissions."""

    class Meta:
        model = ContactEnquiry
        fields = ["name", "email", "phone_number", "message"]
        labels = {
            "name": "Name",
            "email": "Email",
            "phone_number": "Phone Number",
            "message": "Message",
        }
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "id": "id_contact_name",
                    "class": "form-control",
                    "placeholder": "Enter your full name",
                    "autocomplete": "name",
                }
            ),
            "email": forms.EmailInput(
                attrs={
                    "id": "id_contact_email",
                    "class": "form-control",
                    "placeholder": "you@example.com",
                    "autocomplete": "email",
                }
            ),
            "phone_number": forms.TextInput(
                attrs={
                    "id": "id_contact_phone",
                    "class": "form-control",
                    "placeholder": "+91 98765 43210",
                    "type": "tel",
                    "autocomplete": "tel",
                }
            ),
            "message": forms.Textarea(
                attrs={
                    "id": "id_contact_message",
                    "class": "form-control form-textarea",
                    "placeholder": "Write your enquiry message here...",
                    "rows": 4,
                }
            ),
        }
        error_messages = {
            "name": {"required": "Name is required."},
            "email": {
                "required": "Email is required.",
                "invalid": "Please enter a valid email address.",
            },
            "phone_number": {"required": "Phone number is required."},
            "message": {"required": "Message is required."},
        }

    def clean_name(self):
        value = (self.cleaned_data.get("name") or "").strip()
        if len(value) < 2:
            raise forms.ValidationError("Name must be at least 2 characters.")
        return value

    def clean_phone_number(self):
        value = (self.cleaned_data.get("phone_number") or "").strip()
        if not re.fullmatch(r"[\d\s\+\-\(\)]{7,25}", value):
            raise forms.ValidationError("Please enter a valid phone number.")
        digits_only = re.sub(r"\D", "", value)
        if not (7 <= len(digits_only) <= 15):
            raise forms.ValidationError("Phone number must contain between 7 and 15 digits.")
        return value

    def clean_message(self):
        value = (self.cleaned_data.get("message") or "").strip()
        if len(value) < 5:
            raise forms.ValidationError("Message must be at least 5 characters.")
        return value


class TrialSignupForm(forms.ModelForm):
    """Validates 30-day free trial sign-up portal submissions."""

    class Meta:
        model = TrialSignup
        fields = ["email", "first_name", "surname", "marketing_opt_in"]
        error_messages = {
            "email": {
                "required": "Please enter your email address.",
                "invalid": "Please enter a valid email address.",
            },
            "first_name": {"required": "First Name is required."},
            "surname": {"required": "Surname is required."},
        }

    def clean_first_name(self):
        value = (self.cleaned_data.get("first_name") or "").strip()
        if len(value) < 2:
            raise forms.ValidationError("First Name must be at least 2 characters.")
        return value

    def clean_surname(self):
        value = (self.cleaned_data.get("surname") or "").strip()
        if len(value) < 2:
            raise forms.ValidationError("Surname must be at least 2 characters.")
        return value
