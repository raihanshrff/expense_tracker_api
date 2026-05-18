from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Transaction
class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username','email','password']
        extra_kwargs = {
            'password': {'write_only': True}
        }
    def create(self,validated_data):
        user = User.objects.create_user(
            username= validated_data["username"],
            email = validated_data["email"],
            password= validated_data["password"]
        )
        return user
class TransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction
        fields = '__all__'
        read_only_fields = ['user']
    
    def validate_amount(self,value):
        if value <= 0:
            raise serializers.ValidationError(
                "Amount must be greater than zero."
            )
        return value