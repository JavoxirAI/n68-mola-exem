from django.urls import path

from auths.views import login_view, dashboard_view

app_name = 'auths'

urlpatterns = [
    path('login/', login_view, name='login'),
    path('dashboard/', dashboard_view, name='dashboard')
]