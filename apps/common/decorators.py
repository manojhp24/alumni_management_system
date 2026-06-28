from django.shortcuts import redirect
from django.contrib import messages

def role_required(allowed_roles):
    """
    Decorator for views that checks if the user has one of the allowed roles.
    Redirects or raises PermissionDenied.
    """
    def decorator(view_func):
        def _wrapped_view(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return redirect('login')
            
            # Determine role
            user_role = 'guest'
            if request.user.is_superuser or request.user.is_staff:
                user_role = 'admin'
            elif hasattr(request.user, 'student_profile'):
                user_role = 'student'
            elif hasattr(request.user, 'alumni_profile'):
                user_role = 'alumni'
                
            if user_role in allowed_roles:
                # Extra check for pending alumni
                if user_role == 'alumni' and request.user.alumni_profile.approval_status != 'APPROVED':
                    messages.error(request, "Your alumni account registration is pending admin approval.")
                    return redirect('login')
                return view_func(request, *args, **kwargs)
                
            messages.error(request, f"Access denied. You do not have permission to view that page as a {user_role.capitalize()}.")
            
            # Redirect to user's correct dashboard
            if user_role == 'admin':
                return redirect('admin_dashboard')
            elif user_role == 'student':
                return redirect('student_dashboard')
            elif user_role == 'alumni':
                return redirect('alumni_dashboard')
            return redirect('landing')
        return _wrapped_view
    return decorator

def admin_required(view_func):
    return role_required(['admin'])(view_func)

def student_required(view_func):
    return role_required(['student'])(view_func)

def alumni_required(view_func):
    return role_required(['alumni'])(view_func)
