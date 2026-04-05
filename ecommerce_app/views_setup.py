from django.http import HttpResponse
from django.contrib.auth import get_user_model
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def create_admin(request):
    """
    One-time setup view to create admin user.
    Delete this view after using it!
    """
    try:
        User = get_user_model()
        if User.objects.filter(username='admin').exists():
            return HttpResponse(
                "Admin user already exists!<br>"
                "Username: admin<br>"
                "Try logging in at <a href='/admin/'>/admin/</a>"
            )
        
        # Create superuser
        User.objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='admin123'
        )
        
        return HttpResponse(
            "✅ Admin user created successfully!<br><br>"
            "Username: <strong>admin</strong><br>"
            "Password: <strong>admin123</strong><br><br>"
            "Go to <a href='/admin/'>/admin/</a> to login<br><br>"
            "<strong>⚠️ IMPORTANT:</strong> Change this password after logging in!<br>"
            "<strong>⚠️ DELETE this setup URL after use for security!</strong>"
        )
    except Exception as e:
        return HttpResponse(f"Error creating admin: {str(e)}")
