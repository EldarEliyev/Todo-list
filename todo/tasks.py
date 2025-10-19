from celery import shared_task
from django.core.mail import send_mail, get_connection
import ssl

@shared_task
def send_created_task_email(task_title):
    # Create unverified SSL context to avoid certificate verification issues
    try:
        # Create a custom SSL context that doesn't verify certificates
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        
        # Get email connection with custom SSL context
        connection = get_connection()
        connection.ssl_context = ssl_context
        
        # Send email with custom connection
        send_mail(
            subject='New Task Created',
            message=f'A new task "{task_title}" has been created in your ToDo app.',
            from_email="eldar6251@gmail.com",
            recipient_list=["liyev8024@gmail.com"],
            fail_silently=False,
            connection=connection,
        )
    except Exception as e:
        # If email fails, log the error but don't stop the task
        print(f"Email sending failed: {str(e)}")
        # Re-raise the exception so it's properly logged in Celery
        raise e