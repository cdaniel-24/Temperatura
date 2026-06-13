from django.urls import path
from .views import TemperaturaView

urlpatterns = [
    path('temperatura/', TemperaturaView.as_view(), name='temperatura-endpoint'),
]