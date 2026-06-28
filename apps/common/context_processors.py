def user_role_context(request):
    """
    Injects role information and role-specific theme colors
    automatically into the template context.
    """
    if not request.user.is_authenticated:
        return {
            'user_role': 'guest',
            'user_theme': 'blue',
            'theme_colors': {
                'primary': 'mit-blue',
                'primary_hover': 'hover:bg-mit-blue-dark',
                'primary_dark': 'mit-blue-dark',
                'primary_light': 'mit-blue-light',
                'ring': 'focus:ring-mit-blue/10',
                'border': 'focus:border-mit-blue',
                'bg_gradient': 'from-mit-blue-light/10 to-transparent',
            }
        }

    role = 'guest'
    theme = 'blue'
    
    # Check roles
    if request.user.is_superuser or request.user.is_staff:
        role = 'admin'
        theme = 'green'
        theme_colors = {
            'primary': 'mit-green',
            'primary_hover': 'hover:bg-mit-green-dark',
            'primary_dark': 'mit-green-dark',
            'primary_light': 'mit-green-light',
            'ring': 'focus:ring-mit-green/10',
            'border': 'focus:border-mit-green',
            'text_color': 'text-mit-green',
            'bg_light': 'bg-mit-green-light/40',
            'bg_gradient': 'from-mit-green-light/30 to-transparent',
        }
    elif hasattr(request.user, 'student_profile'):
        role = 'student'
        theme = 'orange'
        theme_colors = {
            'primary': 'mit-orange',
            'primary_hover': 'hover:bg-mit-orange-dark',
            'primary_dark': 'mit-orange-dark',
            'primary_light': 'mit-orange-light',
            'ring': 'focus:ring-mit-orange/10',
            'border': 'focus:border-mit-orange',
            'text_color': 'text-mit-orange',
            'bg_light': 'bg-mit-orange-light/40',
            'bg_gradient': 'from-mit-orange-light/30 to-transparent',
        }
    elif hasattr(request.user, 'alumni_profile'):
        role = 'alumni'
        theme = 'blue'
        theme_colors = {
            'primary': 'mit-blue',
            'primary_hover': 'hover:bg-mit-blue-dark',
            'primary_dark': 'mit-blue-dark',
            'primary_light': 'mit-blue-light',
            'ring': 'focus:ring-mit-blue/10',
            'border': 'focus:border-mit-blue',
            'text_color': 'text-mit-blue',
            'bg_light': 'bg-mit-blue-light/40',
            'bg_gradient': 'from-mit-blue-light/30 to-transparent',
        }
    else:
        # Default fallback
        theme_colors = {
            'primary': 'mit-blue',
            'primary_hover': 'hover:bg-mit-blue-dark',
            'primary_dark': 'mit-blue-dark',
            'primary_light': 'mit-blue-light',
            'ring': 'focus:ring-mit-blue/10',
            'border': 'focus:border-mit-blue',
            'text_color': 'text-mit-blue',
            'bg_light': 'bg-mit-blue-light/40',
            'bg_gradient': 'from-mit-blue-light/30 to-transparent',
        }

    return {
        'user_role': role,
        'user_theme': theme,
        'theme_colors': theme_colors,
    }
