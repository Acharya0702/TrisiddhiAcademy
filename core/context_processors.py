from . import demo_data
from notifications.models import Notice

def site_data(request):
    # Database se active notices laao
    latest_notices = Notice.objects.filter(is_active=True).order_by('-created_at')[:5]
    
    # Agar database khali hai toh fallback dummy notices
    notice_list = [n.content for n in latest_notices] if latest_notices else demo_data.NOTICES

    return {
        'site_name': demo_data.SITE_NAME,
        'site_tagline': demo_data.SITE_TAGLINE,
        'site_phone': demo_data.SITE_PHONE,
        'site_email': demo_data.SITE_EMAIL,
        'site_address': demo_data.SITE_ADDRESS,
        'notices': notice_list,
    }