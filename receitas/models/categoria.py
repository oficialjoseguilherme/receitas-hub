from django.db import models

class Categoria(models.Model):
    nome = models.CharField(
        max_length=60,
        unique=True
    )
    descricao = models.TextField()
    ativa = models.BooleanField(default=False)
    ordem_exibicao = models.PositiveIntegerField()

    class Meta:
        ordering = ["ordem_exibicao", "nome"]

    def __str__(self):
        return str(self.nome)
