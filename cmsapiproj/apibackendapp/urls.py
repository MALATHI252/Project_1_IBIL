from django.urls import path

from .views import RegisterViewSet, LoginViewSet,DashboardView,TestRequestView,CustomTokenRefreshView

urlpatterns = [
    path('register/', RegisterViewSet.as_view()),     
    path('login/', LoginViewSet.as_view()),
    path('dashboard/', DashboardView.as_view()),
    
    path('test-request/', TestRequestView.as_view()),
    path(
    'token/refresh/',
    CustomTokenRefreshView.as_view(),
    name='token_refresh'
),
    
]