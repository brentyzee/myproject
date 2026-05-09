from django.http import JsonResponse
from django.core.mail import send_mail
from django.conf import settings

def send_test_email(request):
    try:
        send_mail(
            subject='Django Email Test',
            message='This is a test \
        \email from Django.',
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=['oclaritbrent2@gmail.com'],
            fail_silently=False,
        )

        return JsonResponse({
            'message': 'Email sent successfully'
        })

    except Exception as e:
        return JsonResponse({
            'error': str(e)
        }, status=500)