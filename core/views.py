from django.shortcuts import render, redirect
from django.contrib import messages
from django.conf import settings
from django.core.mail import send_mail
from .models import ProfileImage, Project, ContactMessage


def home(request):
    profile_image = ProfileImage.objects.filter(is_active=True).first()
    projects      = Project.objects.filter(is_published=True)

    if request.method == 'POST':
        name    = request.POST.get('name', '').strip()
        email   = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip()
        service = request.POST.get('service', '').strip()
        msg     = request.POST.get('message', '').strip()

        if name and email and msg:
            ContactMessage.objects.create(
                name=name, email=email,
                subject=subject, service=service, message=msg
            )

            email_subject = subject or f"New portfolio message from {name}"
            email_message = (
                f"Name: {name}\n"
                f"Email: {email}\n"
                f"Service: {service or 'Not specified'}\n\n"
                f"Message:\n{msg}"
            )

            try:
                send_mail(
                    email_subject,
                    email_message,
                    settings.EMAIL_HOST_USER,
                    [settings.EMAIL_HOST_USER],
                    fail_silently=False,
                )
                messages.success(request, f"Thanks {name}! I'll reply to {email} within a few hours.")
            except Exception:
                messages.warning(
                    request,
                    "Your message was saved, but the email notification could not be sent."
                )
        else:
            messages.error(request, "Please fill in all required fields.")

        return redirect('home')

    return render(request, 'index.html', {
        'profile_image': profile_image,
        'projects':      projects,
    })
