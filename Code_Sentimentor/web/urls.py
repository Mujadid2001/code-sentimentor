from django.urls import path
from . import views

urlpatterns = [
    path('', views.CodeAnalysisView.as_view(), name='index'),
]