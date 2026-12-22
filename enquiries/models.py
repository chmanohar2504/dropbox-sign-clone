from django.db import models


COUNTRY_CHOICES = [
    ("", "Country *"),
    ("India", "India"),
    ("United States", "United States"),
    ("United Kingdom", "United Kingdom"),
    ("Canada", "Canada"),
    ("Australia", "Australia"),
    ("Germany", "Germany"),
    ("France", "France"),
    ("Singapore", "Singapore"),
    ("United Arab Emirates", "United Arab Emirates"),
    ("Japan", "Japan"),
    ("Other", "Other"),
]

POTENTIAL_USERS_CHOICES = [
    ("", "Company Size *"),
    ("1-5", "1–5 users"),
    ("6-20", "6–20 users"),
    ("21-50", "21–50 users"),
    ("51-100", "51–100 users"),
    ("101-500", "101–500 users"),
    ("500+", "500+ users"),
]


class DemoEnquiry(models.Model):
    """Stores demo enquiry submissions from the homepage modal and Contact Sales page."""

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(max_length=254)
    company = models.CharField(max_length=150, blank=True, default="")
    phone = models.CharField(max_length=30)
    country = models.CharField(max_length=80, choices=COUNTRY_CHOICES)
    potential_users = models.CharField(max_length=20, choices=POTENTIAL_USERS_CHOICES)
    message = models.TextField(verbose_name="How can we help?")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Demo Enquiry"
        verbose_name_plural = "Demo Enquiries"

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.email})"

    def to_dict(self):
        return {
            "id": self.id,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "email": self.email,
            "company": self.company,
            "phone": self.phone,
            "country": self.country,
            "potential_users": self.potential_users,
            "message": self.message,
            "created_at": self.created_at.isoformat(),
        }


class ContactEnquiry(models.Model):
    """Stores general business website contact/enquiry form submissions."""

    name = models.CharField(max_length=150)
    email = models.EmailField(max_length=254)
    phone_number = models.CharField(max_length=30)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Contact Enquiry"
        verbose_name_plural = "Contact Enquiries"

    def __str__(self):
        return f"{self.name} ({self.email})"

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "phone_number": self.phone_number,
            "message": self.message,
            "created_at": self.created_at.isoformat(),
        }


class TrialSignup(models.Model):
    """Stores 30-day free trial sign-up portal submissions."""

    email = models.EmailField(max_length=254)
    first_name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)
    marketing_opt_in = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Trial Sign-Up"
        verbose_name_plural = "Trial Sign-Ups"

    def __str__(self):
        return f"{self.first_name} {self.surname} ({self.email})"

    def to_dict(self):
        return {
            "id": self.id,
            "email": self.email,
            "first_name": self.first_name,
            "surname": self.surname,
            "marketing_opt_in": self.marketing_opt_in,
            "created_at": self.created_at.isoformat(),
        }
