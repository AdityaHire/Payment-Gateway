from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction, IntegrityError
from .models import Payment
from .serializers import PaymentSerializer
from .tasks import process_payment


class CreatePaymentView(APIView):

    @transaction.atomic
    def post(self, request):

        transaction_id = request.data.get("transaction_id")
        amount = request.data.get("amount")

        existing = Payment.objects.filter(transaction_id=transaction_id).first()
        if existing:
            serializer = PaymentSerializer(existing)
            return Response(serializer.data)

        try:
            payment = Payment.objects.create(
                transaction_id=transaction_id,
                amount=amount,
                status="PENDING"
            )
        except IntegrityError:
            payment = Payment.objects.get(transaction_id=transaction_id)
            serializer = PaymentSerializer(payment)
            return Response(serializer.data)

        process_payment.delay(str(payment.id))

        serializer = PaymentSerializer(payment)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class PaymentStatusView(APIView):

    def get(self, request, transaction_id):
        payment = Payment.objects.filter(transaction_id=transaction_id).first()
        if not payment:
            return Response({"error": "Not found"}, status=404)

        serializer = PaymentSerializer(payment)
        return Response(serializer.data)