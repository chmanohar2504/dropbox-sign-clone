from django.contrib import messages
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_GET, require_POST

from .forms import ContactEnquiryForm, DemoEnquiryForm, TrialSignupForm
from .models import ContactEnquiry, DemoEnquiry, TrialSignup


def home(request):
    """Render the Dropbox Sign-style homepage with the demo enquiry form."""
    form = DemoEnquiryForm()
    return render(request, "index.html", {"form": form})


def signup(request):
    """Render and save 30-day free trial sign-up portal submissions."""
    if request.method == "POST":
        is_ajax = request.headers.get("X-Requested-With") == "XMLHttpRequest" or (
            "application/json" in request.headers.get("Accept", "")
        )
        form = TrialSignupForm(request.POST)
        if form.is_valid():
            trial = form.save()
            success_msg = (
                f"Welcome, {trial.first_name} {trial.surname}! "
                f"Your 30-day free trial for {trial.email} has been saved."
            )
            if is_ajax:
                return JsonResponse(
                    {
                        "success": True,
                        "message": success_msg,
                        "signup": trial.to_dict(),
                    },
                    status=201,
                )
            messages.success(request, success_msg)
            return redirect("enquiries:signup")

        if is_ajax:
            errors = {field: [str(err) for err in err_list] for field, err_list in form.errors.items()}
            return JsonResponse(
                {
                    "success": False,
                    "message": "Please fill in all required fields correctly.",
                    "errors": errors,
                },
                status=400,
            )
        messages.error(request, "Please fill in all required fields correctly.")
        return render(request, "signup.html", {"form": form}, status=400)

    return render(request, "signup.html")


@require_POST
def submit_demo_enquiry(request):
    """Validate and save a demo enquiry submission from the modal."""
    is_ajax = request.headers.get("X-Requested-With") == "XMLHttpRequest" or (
        "application/json" in request.headers.get("Accept", "")
    )

    form = DemoEnquiryForm(request.POST)
    if form.is_valid():
        enquiry = form.save()
        success_msg = (
            "Thank you! Your demo request has been received. "
            "A Dropbox Sign specialist will reach out to you shortly."
        )
        if is_ajax:
            return JsonResponse(
                {
                    "success": True,
                    "message": success_msg,
                    "enquiry": enquiry.to_dict(),
                },
                status=201,
            )
        messages.success(request, success_msg)
        return redirect("enquiries:home")

    if is_ajax:
        errors = {field: [str(err) for err in err_list] for field, err_list in form.errors.items()}
        return JsonResponse(
            {
                "success": False,
                "message": "Please correct the highlighted fields and try again.",
                "errors": errors,
            },
            status=400,
        )

    messages.error(request, "Please correct the errors in the demo form and try again.")
    return render(request, "index.html", {"form": form, "open_demo_modal": True}, status=400)


@require_GET
def enquiries_api(request):
    """Return all submitted demo enquiries in JSON format."""
    enquiries = DemoEnquiry.objects.all()
    data = [enquiry.to_dict() for enquiry in enquiries]
    return JsonResponse({"count": len(data), "enquiries": data})


def contact(request):
    """Render and handle the Contact Sales / Get a Demo page."""
    if request.method == "POST":
        form = DemoEnquiryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Thank you! Your demo request has been submitted. A Dropbox Sign specialist will contact you shortly.",
            )
            return redirect("enquiries:contact")
        messages.error(request, "Please correct the highlighted fields and try again.")
    else:
        form = DemoEnquiryForm()
    return render(request, "contact.html", {"form": form})


@require_GET
def contact_enquiries_api(request):
    """Return all submitted contact enquiries in JSON format."""
    enquiries = ContactEnquiry.objects.all()
    data = [enquiry.to_dict() for enquiry in enquiries]
    return JsonResponse({"count": len(data), "enquiries": data})


@require_GET
def signups_api(request):
    """Return all 30-day free trial sign-ups in JSON format."""
    signups = TrialSignup.objects.all()
    data = [item.to_dict() for item in signups]
    return JsonResponse({"count": len(data), "signups": data})
