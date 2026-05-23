from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from rest_framework.response import Response
from rest_framework import status
from .serializers import RegisterSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework import viewsets
from .models import Transaction
from .serializers import TransactionSerializer
from django.db.models import Sum

# authentication views
class ProtectedView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request):
        return Response(
            {
                "message":"You are authenticated.",
                "user": request.user.username
            }
        )

class TransactionViewSet(viewsets.ModelViewSet):
    serializer_class = TransactionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        query_set = Transaction.objects.filter(user=self.request.user)

        category = self.request.query_params.get('category')
        transaction_type = self.request.query_params.get('type')
        # date range filtering
        start_date = self.request.query_params.get('start_date')
        end_date = self.request.query_params.get('end_date')

        if category:
            query_set = query_set.filter(category=category)
        if transaction_type:
            query_set = query_set.filter(type=transaction_type)
        if start_date:
            query_set = query_set.filter(date__gte=start_date)
        if end_date:
            query_set = query_set.filter(date__lte=end_date)
        return query_set
    def perform_create(self,serializer):
        serializer.save(user=self.request.user)

# Summary view
class SummaryView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request):
        transactions = Transaction.objects.filter(user=request.user)
        income = transactions.filter(
            type = 'income'
        ).aggregate(
            total = Sum('amount')
        )['total'] or 0
        expense = transactions.filter(
            type ='expense'
        ).aggregate(
            total = Sum('amount')
        )['total'] or 0
        balance = income - expense
        expense_breakdown = transactions.filter(
            type = 'expense'
        ).values('category'
        ).annotate(total = Sum('amount')
        )
        
        return Response(
            {
                "success": True,
                "message": "Summary retrieved successfully",
                "data" : {
                    "income": income,
                    "expense": expense,
                    "balance": balance,
                    "expense_breakdown": expense_breakdown
                }
            }
        )
# Register view
class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message":"User created successfully"}, 
                    status= status.HTTP_201_CREATED
                    )
        return Response(
            serializer.errors,
            status = status.HTTP_400_BAD_REQUEST
            )