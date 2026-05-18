from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Transaction(models.Model):
    TRANSACTION_TYPES = (
        ('income','Income'),
        ('expense','Expense'),
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=10,decimal_places=2)
    category = models.CharField(max_length=100)

    type = models.CharField(
        max_length=10,
        choices = TRANSACTION_TYPES
    )
    date = models.DateField()
    def __str__(self):
        return self.title