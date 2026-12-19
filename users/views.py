from django.shortcuts import render
from rest_framework import generics
from .serializers import RegisterSerializer, UserListSerializer
from .models import User
from rest_framework.permissions import AllowAny
from rest_framework.permissions import IsAdminUser


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]
    
class UserListView(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [IsAdminUser]  #só admin pode listar

