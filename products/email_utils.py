from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from .models import StockNotification
from datetime import datetime


def send_stock_notification_email(notification):
    """Send email notification when product is back in stock"""
    try:
        subject = f"{notification.product.name} is Back in Stock!"
        
        # Create HTML message
        html_message = render_to_string('emails/stock_notification.html', {
            'user': notification.user,
            'product': notification.product,
            'variant': notification.variant,
        })
        
        # Create plain text message
        plain_message = strip_tags(html_message)
        
        # Send email
        send_mail(
            subject=subject,
            message=plain_message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[notification.email],
            html_message=html_message,
            fail_silently=False,
        )
        
        # Mark as notified
        notification.notified = True
        notification.notified_at = datetime.now()
        notification.save()
        
        return True
        
    except Exception as e:
        print(f"Error sending stock notification email: {e}")
        return False


def notify_stock_available(product, variant=None):
    """Notify all users waiting for a product/variant to be back in stock"""
    if variant:
        notifications = StockNotification.objects.filter(
            product=product,
            variant=variant,
            notified=False
        )
    else:
        notifications = StockNotification.objects.filter(
            product=product,
            variant__isnull=True,
            notified=False
        )
    
    success_count = 0
    for notification in notifications:
        if send_stock_notification_email(notification):
            success_count += 1
    
    return success_count