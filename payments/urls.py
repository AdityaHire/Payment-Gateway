from django.urls import path
from .views import CreatePaymentView, PaymentStatusView

urlpatterns = [
    path('payments/', CreatePaymentView.as_view()),
    path('payments/<str:transaction_id>/', PaymentStatusView.as_view()),
]