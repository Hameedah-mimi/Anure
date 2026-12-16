from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods

from .forms import ContactInquiryForm


def home(request):
    form = ContactInquiryForm()
    return render(request, 'core/home.html', {'form': form})


@require_http_methods(['POST'])
def contact_submit(request):
    form = ContactInquiryForm(request.POST)
    if form.is_valid():
        inquiry = form.save()
        # Notify brand owner
        try:
            body = (
                f'New enquiry from {inquiry.name}\n'
                f'Email: {inquiry.email}\n'
                f'Phone: {inquiry.phone or "—"}\n'
                f'Service: {inquiry.get_service_display()}\n\n'
                f'{inquiry.message}'
            )
            send_mail(
                subject=f'[Anure Cultures] Enquiry — {inquiry.get_service_display()}',
                message=body,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.CONTACT_NOTIFY_EMAIL],
                fail_silently=True,
            )
        except Exception:
            pass
        messages.success(
            request,
            'Thank you. Your message has been received. We will respond shortly.',
        )
        return redirect('/#contact')
    messages.error(request, 'Please correct the errors below and try again.')
    return render(request, 'core/home.html', {'form': form})
