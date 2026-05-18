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
        return Transaction.objects.filter(
            user=self.request.user
        )
    def perform_create(self,serializer):
        serializer.save(user=self.request.user)
    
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