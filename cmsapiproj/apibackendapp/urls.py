from django.urls import path

from .views import RegisterViewSet, LoginViewSet,DashboardView,CustomTokenRefreshView,LogoutView

urlpatterns = [
    path('register/', RegisterViewSet.as_view()),     
    path('login/', LoginViewSet.as_view()),
    path('dashboard/', DashboardView.as_view()),
    path('token/refresh/', CustomTokenRefreshView.as_view()),
    path('logout/', LogoutView.as_view()), 

    
]