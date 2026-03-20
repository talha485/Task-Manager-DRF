from rest_framework import viewsets
from rest_framework.generics import ListAPIView
from rest_framework.views import APIView
from rest_framework.response import Response

from .filters import ManagerFilter
from .models import Manager  # your model
from .serializers import ManagerSerializer
from django_filters.rest_framework import DjangoFilterBackend

class ManagerViewSet(viewsets.ModelViewSet):
    serializer_class = ManagerSerializer
    queryset = Manager.objects.all()
    filter_backends = [DjangoFilterBackend]
    filterset_class = ManagerFilter
    search_fields = ['user','project','status']

