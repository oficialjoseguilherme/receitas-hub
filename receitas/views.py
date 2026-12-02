from rest_framework import viewsets
from .models import Receita
from .serializers import ReceitaSerializer


# Responsável pelas operações de CRUD das receitas
class ReceitaViewSet(viewsets.ModelViewSet):
    queryset = Receita.objects.all()
    serializer_class = ReceitaSerializer
