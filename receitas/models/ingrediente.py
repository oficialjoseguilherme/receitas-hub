from django.db import models

class Ingrediente(models.Model):

    class Unidade_Padrao(models.TextChoices):
        GRAMA = "GRAMA", "g"
        MILILITRO = "MILILITRO", "ml"
        UNIDADE = "UNIDADE", "un"
        XICARA = "XICARA", "xícara"
        COLHER = "COLHER", "colher"

    
    nome = models.CharField(max_length=80, unique=True)
    unidade_padrao = models.CharField(
        max_length=32,
        choices=Unidade_Padrao.choices,
        default=Unidade_Padrao.GRAMA
    )
    calorias_por_100g = models.DecimalField(max_digits=6, decimal_places=1)
    eh_alergenico = models.BooleanField(default=False)