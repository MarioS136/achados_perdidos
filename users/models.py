from django.db import models
from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    bi = models.CharField(max_length=20, blank=True, null=True)
    numero_estudante = models.CharField(max_length=20, unique=True)
    curso = models.CharField(max_length=100, blank=True, null=True)
    bi_hash = models.CharField(max_length=255)
    is_validated = models.BooleanField(default=False)  # indica se foi validado pela instituição