from django.db import models
from .receita import Receita
from .ingrediente import Ingrediente
from .unidade_padrao import Unidade_Padrao
from django.core.validators import MinValueValidator
from decimal import Decimal

class Ingrediente_Receita(models.Model):
    receita = models.ForeignKey(Receita, on_delete=models.CASCADE, related_name="itens")
    ingrediente = models.ForeignKey(Ingrediente, on_delete=models.PROTECT, related_name="usos")
    quantidade = models.DecimalField(
        max_digits=8, 
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))]
    )
    unidade = models.CharField(
        max_length=32,
        choices=Unidade_Padrao.choices
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["receita", "ingrediente"],
                name="unico_ingrediente_por_receita"
            )
        ]

        ordering = ["receita", "ingrediente"]

    def __str__(self):
        return f"{self.receita.titulo}: {self.ingrediente.nome}"
