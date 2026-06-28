from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.db import transaction
from django.contrib.auth.models import User
from .forms import LoginForm, StudentRegistrationForm, AlumniRegistrationForm

def redirect_logged_in_user(user):
    """Helper to redirect authenticated users to their correct dashboard."""
    if user.is_superuser or user.is_staff:
        return redirect('admin_dashboard')
    elif hasattr(user, 'student_profile'):
        return redirect('student_dashboard')
    elif hasattr(user, 'alumni_profile'):
        return redirect('alumni_dashboard')
    return redirect('landing')

def landing_view(request):
    """Renders the college-branded portal selection landing page."""
    if request.user.is_authenticated:
        return redirect_logged_in_user(request.user)
    return render(request, 'accounts/landing.html')

def login_view(request):
    """Renders the role-based login selector interface and handles login submission."""
    if request.user.is_authenticated:
        return redirect_logged_in_user(request.user)

    form = LoginForm()
    
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username_or_email = form.cleaned_data['username']
            password = form.cleaned_data['password']
            role = form.cleaned_data['role']
            
            # Resolve username if email is provided
            username = username_or_email
            if '@' in username_or_email:
                try:
                    user_obj = User.objects.get(email=username_or_email)
                    username = user_obj.username
                except User.DoesNotExist:
                    pass

            # Authenticate credentials
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                # Role checks
                if role == 'student':
                    if not hasattr(user, 'student_profile'):
                        form.add_error(None, "This account is not registered as a Student.")
                    else:
                        login(request, user)
                        messages.success(request, f"Welcome back, {user.username}!")
                        return redirect('student_dashboard')
                        
                elif role == 'alumni':
                    if not hasattr(user, 'alumni_profile'):
                        form.add_error(None, "This account is not registered as an Alumni.")
                    else:
                        profile = user.alumni_profile
                        if profile.approval_status == 'PENDING':
                            form.add_error(None, "Your alumni account registration is pending administrator approval.")
                        elif profile.approval_status == 'REJECTED':
                            form.add_error(None, "Your alumni account registration was rejected by the administrator.")
                        else:
                            login(request, user)
                            messages.success(request, f"Welcome back, {user.username}!")
                            return redirect('alumni_dashboard')
                            
                elif role == 'admin':
                    if not (user.is_staff or user.is_superuser):
                        form.add_error(None, "This account does not have administrator privileges.")
                    else:
                        login(request, user)
                        messages.success(request, "Welcome to the Administration Board!")
                        return redirect('admin_dashboard')
                else:
                    form.add_error(None, "Invalid portal selected.")
            else:
                form.add_error(None, "Invalid username/email or password.")
                
    return render(request, 'accounts/login.html', {'form': form})

def register_view(request):
    """Renders the registration interface and handles student and alumni registration."""
    if request.user.is_authenticated:
        return redirect_logged_in_user(request.user)

    student_form = StudentRegistrationForm()
    alumni_form = AlumniRegistrationForm()
    active_role = 'alumni'  # default tab

    if request.method == 'POST':
        role = request.POST.get('role', 'alumni')
        active_role = role
        
        if role == 'student':
            student_form = StudentRegistrationForm(request.POST)
            if student_form.is_valid():
                with transaction.atomic():
                    student_form.save()
                messages.success(request, "Student account created successfully! Please log in.")
                return redirect('login')
        else:
            alumni_form = AlumniRegistrationForm(request.POST)
            if alumni_form.is_valid():
                with transaction.atomic():
                    alumni_form.save()
                messages.warning(
                    request, 
                    "Alumni account registered! Your profile is pending admin approval before you can log in."
                )
                return redirect('login')
                
    context = {
        'student_form': student_form,
        'alumni_form': alumni_form,
        'active_role': active_role
    }
    return render(request, 'accounts/register.html', context)

def logout_view(request):
    """Logs out the active user and redirects to the landing page."""
    logout(request)
    messages.info(request, "You have been logged out successfully.")
    return redirect('landing')
