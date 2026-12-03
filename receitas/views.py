from rest_framework import viewsets
from rest_framework.exceptions import ValidationError
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import F
from .models import Receita
from .serializers import ReceitaSerializer


# É responsável pelas operações de CRUD das receitas
class ReceitaViewSet(viewsets.ModelViewSet):
    queryset = Receita.objects.all()
    serializer_class = ReceitaSerializer

    # Filtra as receitas por dificuldade e tempo de preparo
    def get_queryset(self):
        queryset = super().get_queryset()

        # Vai aplicar os filtros somente na listagem
        if self.action != 'list':
            return queryset

        dificuldade = self.request.query_params.get('dificuldade')
        tempo_max = self.request.query_params.get('tempo_max')

        # Filtro por dificuldade
        if dificuldade is not None:
            dificuldade = dificuldade.upper()

            if dificuldade not in Receita.Dificuldade.values:
                raise ValidationError({
                    'dificuldade': 'Informe facil, media ou dificil.'
                })

            queryset = queryset.filter(dificuldade=dificuldade)

        # Filtro por tempo máximo de preparo
        if tempo_max is not None:
            try:
                tempo_max = int(tempo_max)
            except ValueError:
                raise ValidationError({
                    'tempo_max': 'Informe um número inteiro.'
                })

            if tempo_max <= 0:
                raise ValidationError({
                    'tempo_max': 'O tempo máximo deve ser maior que zero.'
                })

            queryset = queryset.filter(
                tempo_preparo_min__lte=tempo_max
            )

        return queryset

    # Adiciona uma curtida à receita
    @action(detail=True, methods=['post'])
    def curtir(self, request, pk=None):
        receita = self.get_object()

        Receita.objects.filter(pk=receita.pk).update(
            curtidas=F('curtidas') + 1
        )

        receita.refresh_from_db()

        return Response({
            'id': receita.id,
            'curtidas': receita.curtidas
        })