from django.urls import path,include
from .views import RegisterView, ProtectedView
from rest_framework.routers import DefaultRouter
from .views import TransactionViewSet
from .views import SummaryView


from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

router = DefaultRouter()
router.register(
    'transactions',
    TransactionViewSet,
    basename = 'transaction'
)

urlpatterns = [
    path('register/', RegisterView.as_view(), name= 'register'),
    path('login/', TokenObtainPairView.as_view(), name = 'token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name = 'token_refresh'),
    path('protected/', ProtectedView.as_view(),name = 'protected'),
    path('summary/', SummaryView.as_view(), name = 'summary'),
    path('',include(router.urls)),
]