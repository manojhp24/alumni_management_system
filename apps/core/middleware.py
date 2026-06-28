from django.shortcuts import render
from apps.settings_app.models import SystemSetting

class MaintenanceModeMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        path = request.path
        
        # Bypass for Django admin, SAMS configuration settings, authentication endpoints, and assets
        if (path.startswith('/admin/') or 
            path.startswith('/login/') or 
            path.startswith('/logout/') or 
            path.startswith('/settings/') or 
            path.startswith('/static/') or 
            path.startswith('/media/')):
            return self.get_response(request)

        # Bypass for superusers and SAMS admin role
        if request.user.is_authenticated:
            user_role = request.session.get('user_role')
            if request.user.is_superuser or user_role == 'admin':
                return self.get_response(request)

        # Check maintenance mode status
        try:
            settings = SystemSetting.get_settings()
            if settings.maintenance_mode:
                return render(request, 'core/maintenance.html', status=503)
        except Exception:
            pass

        return self.get_response(request)
