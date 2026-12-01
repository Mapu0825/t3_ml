from django.conf import settings


def api_url(request):
    return {"api_url": settings.API_URL.rstrip("/")}
