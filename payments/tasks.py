import random
import time
from celery import shared_task
from .models import Payment

@shared_task(bind=True, max_retries=3)
def process_payment(self, payment_id):
    try:
        payment = Payment.objects.get(id=payment_id)

        # Simulate bank processing
        time.sleep(2)

        # Random success/failure simulation
        if random.choice([True, False]):
            payment.status = "SUCCESS"
        else:
            payment.status = "FAILED"

        payment.save()

    except Exception as exc:
        self.retry(exc=exc, countdown=5)