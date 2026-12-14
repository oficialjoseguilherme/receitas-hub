from django.db import models

class Autor(models.Model):
    nome = models.CharField(max_length=120)
    email = models.EmailField(max_length=254, unique=True)
    biografia = models.TextField(blank=True)
    data_cadastro = models.DateTimeField(auto_now_add=True)
