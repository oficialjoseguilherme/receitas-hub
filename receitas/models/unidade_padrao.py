from django.db import models

class Unidade_Padrao(models.TextChoices):
    GRAMA = "GRAMA", "g"
    MILILITRO = "MILILITRO", "ml"
    UNIDADE = "UNIDADE", "un"
    XICARA = "XICARA", "xícara"
    COLHER = "COLHER", "colher"