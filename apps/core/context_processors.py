from apps.settings_app.models import SystemSetting

def system_settings_context(request):
    """
    Exposes the singleton SystemSetting instance globally to templates.
    Caches database errors (such as during initial migrations) to prevent application crash.
    """
    try:
        return {
            'system_settings': SystemSetting.get_settings()
        }
    except Exception:
        return {}
