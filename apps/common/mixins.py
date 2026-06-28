from django.contrib.auth.mixins import AccessMixin
from django.shortcuts import redirect
from django.contrib import messages

class RoleRequiredMixin(AccessMixin):
    """
    Mixin to enforce role-based access control.
    """
    allowed_roles = []

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()

        user_role = 'guest'
        if request.user.is_superuser or request.user.is_staff:
            user_role = 'admin'
        elif hasattr(request.user, 'student_profile'):
            user_role = 'student'
        elif hasattr(request.user, 'alumni_profile'):
            user_role = 'alumni'

        if user_role in self.allowed_roles:
            # Check for pending alumni status
            if user_role == 'alumni' and request.user.alumni_profile.approval_status != 'APPROVED':
                messages.error(request, "Your alumni account registration is pending admin approval.")
                return redirect('login')
            return super().dispatch(request, *args, **kwargs)

        messages.error(request, f"Access denied. You do not have permission to view that page as a {user_role.capitalize()}.")
        
        # Redirect to correct dashboard
        if user_role == 'admin':
            return redirect('admin_dashboard')
        elif user_role == 'student':
            return redirect('student_dashboard')
        elif user_role == 'alumni':
            return redirect('alumni_dashboard')
        return redirect('landing')

class AdminRequiredMixin(RoleRequiredMixin):
    allowed_roles = ['admin']

class StudentRequiredMixin(RoleRequiredMixin):
    allowed_roles = ['student']

class AlumniRequiredMixin(RoleRequiredMixin):
    allowed_roles = ['alumni']
