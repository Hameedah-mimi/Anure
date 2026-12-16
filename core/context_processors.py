from django.conf import settings


def brand(request):
    return {'brand': getattr(settings, 'BRAND', {})}
