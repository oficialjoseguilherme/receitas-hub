from django.db import models
from .autor import Autor
from .ingrediente import Ingrediente
from .categoria import Categoria

class Receita(models.Model):

    class Dificuldade(models.TextChoices):
        FACIL = "FACIL", "Fácil"
        MEDIA = "MEDIA", "Média"
        DIFICIL = "DIFICIL", "Difícil"

    autor = models.ForeignKey(
        Autor,
        on_delete=models.PROTECT,
        related_name="receitas",
        default=None,
        null=True,
    )
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT,
        related_name="receitas",
        default=None,
        null=True,
    )
    titulo = models.CharField(max_length=128)
    ingredientes = models.ManyToManyField(
        Ingrediente,
        through="Ingrediente_Receita",
        related_name="receitas"
    )
    modo_preparo = models.TextField()
    tempo_preparo_min = models.PositiveSmallIntegerField()
    porcoes = models.PositiveSmallIntegerField()
    dificuldade = models.CharField(
        max_length=16,
        choices=Dificuldade.choices,
        default=Dificuldade.FACIL
    )
    curtidas = models.PositiveBigIntegerField(default=0)
    criado_em = models.DateTimeField(auto_now_add=True)
    eh_vegetariano = models.BooleanField(default=False)

    class Meta:
        ordering = ["-criado_em", "titulo"]

    def __str__(self):
        return str(self.titulo)