from django.db import models
from django.db import models
from django.conf import settings
from django.contrib.auth import get_user_model
from users.models import User


User = get_user_model()

class Item(models.Model):

    TIPO_CHOICES = [
        ('perdido', 'Perdido'),
        ('encontrado', 'Encontrado'),
    ]

    STATUS_CHOICES = [
        ('pendente', 'Pendente'),
        ('recuperado', 'Recuperado'),
    ]

    CATEGORIA_CHOICES = [
        ('documento', 'Documento'),
        ('eletronico', 'Eletrônico'),
        ('bolsa', 'Bolsa/Mochila'),
        ('roupa', 'Roupa'),
        ('outros', 'Outros'),
    ]

    categoria = models.CharField(
        max_length=20,
        choices=CATEGORIA_CHOICES,
        default='outros'
    )


    user = models.ForeignKey(User, on_delete=models.CASCADE)

    titulo = models.CharField(max_length=200)
    descricao = models.TextField()

    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)

    local = models.CharField(max_length=200)

    imagem = models.ImageField(upload_to='items/', blank=True, null=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pendente'
    )

    data = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo
    
class Observation(models.Model):
    item = models.ForeignKey('Item', on_delete=models.CASCADE, related_name='observacoes')
    descricao = models.TextField()
    criada_por = models.ForeignKey('users.User', on_delete=models.SET_NULL, null=True)
    criada_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.item.titulo} - {self.criada_em.strftime('%d/%m/%Y %H:%M')}"
    

