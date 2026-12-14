from django.db import models
from .unidade_padrao import Unidade_Padrao

class Ingrediente(models.Model):
    nome = models.CharField(max_length=80, unique=True)
    unidade_padrao = models.CharField(
        max_length=32,
        choices=Unidade_Padrao.choices,
        default=Unidade_Padrao.GRAMA
    )
    calorias_por_100g = models.DecimalField(
        max_digits=6, 
        decimal_places=1,
        blank=True,
        null=True
    )   
    eh_alergenico = models.BooleanField(default=False)

    class Meta:
        ordering = ['nome']

    def __str__(self):
        return str(self.nome)
