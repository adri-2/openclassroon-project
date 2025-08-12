from django.urls import path
from .views import LoginPageView,logout_user,check_data_view,session_cookie_view

urlpatterns = [
    path('login',LoginPageView.as_view(),name='login'),
 
    path('logout/', logout_user, name='logout'),
    path('cookies/', check_data_view, name='cookies'),
     path('set/', session_cookie_view),
]
