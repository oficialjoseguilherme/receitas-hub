from django.db.models.deletion import ProtectedError
from rest_framework import status
from rest_framework import viewsets
from rest_framework.exceptions import ValidationError
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from django.db.models import Count, F, Sum
from .models import Receita
from .models.autor import Autor
from .models.categoria import Categoria
from .models.ingrediente import Ingrediente
from .serializers import (
    ReceitaSerializer,
    AutorSerializer,
    CategoriaSerializer,
    IngredienteSerializer
)


# É responsável pelas operações de CRUD das receitas
class ReceitaViewSet(viewsets.ModelViewSet):
    queryset = Receita.objects.select_related(
        'autor', 'categoria'
    ).prefetch_related('itens')
    serializer_class = ReceitaSerializer

    # Filtra as receitas por dificuldade e tempo de preparo
    def get_queryset(self):
        queryset = super().get_queryset()

        # Vai aplicar os filtros somente na listagem
        if self.action != 'list':
            return queryset

        dificuldade = self.request.query_params.get('dificuldade')
        tempo_max = self.request.query_params.get('tempo_max')
        categoria = self.request.query_params.get('categoria')
        autor = self.request.query_params.get('autor')
        ingrediente = self.request.query_params.get('ingrediente')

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
                    # Filtro por categoria
        if categoria is not None:
            try:
                categoria = int(categoria)
            except ValueError:
                raise ValidationError({
                    'categoria': 'Informe um ID inteiro.'
                })

            queryset = queryset.filter(categoria_id=categoria)

        # Filtro por autor
        if autor is not None:
            try:
                autor = int(autor)
            except ValueError:
                raise ValidationError({
                    'autor': 'Informe um ID inteiro.'
                })

            queryset = queryset.filter(autor_id=autor)

        # Filtro por ingrediente
        if ingrediente is not None:
            try:
                ingrediente = int(ingrediente)
            except ValueError:
                raise ValidationError({
                    'ingrediente': 'Informe um ID inteiro.'
                })

            queryset = queryset.filter(
                ingredientes__id=ingrediente
            ).distinct()

        return queryset

    # Adiciona uma curtida à receita
    @action(detail=True, methods=['post'])
    def curtir(self, request, pk=None):
        receita = self.get_object()

        # Impede a alteração manual da quantidade de curtidas
        if request.data:
            raise ValidationError({
                'detail': 'A ação de curtir não aceita dados. Cada solicitação adiciona apenas uma curtida.'
            })

        Receita.objects.filter(pk=receita.pk).update(
            curtidas=F('curtidas') + 1
        )

        receita.refresh_from_db()

        return Response({
            'id': receita.id,
            'curtidas': receita.curtidas
        })
    
 # Retorna um resumo das receitas cadastradas
@api_view(['GET'])
def resumo_receitas(request):
    receitas = Receita.objects.all()

    # Total de receitas por categoria (agregação no banco)
    por_categoria = Categoria.objects.annotate(
        total=Count('receitas')
    ).values('id', 'nome', 'total')

    return Response({
        'total_receitas': receitas.count(),
        'total_curtidas': receitas.aggregate(
            total=Sum('curtidas')
        )['total'] or 0,
        'receitas_faceis': receitas.filter(dificuldade='FACIL').count(),
        'receitas_medias': receitas.filter(dificuldade='MEDIA').count(),
        'receitas_dificeis': receitas.filter(dificuldade='DIFICIL').count(),
        'receitas_por_categoria': list(por_categoria)
    })

# Vai impedir a exclusão de registros vinculados a receitas
class ExclusaoProtegidaMixin:
    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {
                    'detail': 'Não é possível excluir este registro, pois ele está vinculado a uma receita.'
                },
                status=status.HTTP_409_CONFLICT
            )
        
# Faz operações de CRUD dos autores
class AutorViewSet(ExclusaoProtegidaMixin, viewsets.ModelViewSet):
    queryset = Autor.objects.all()
    serializer_class = AutorSerializer


# operações de CRUD das categorias
class CategoriaViewSet(ExclusaoProtegidaMixin, viewsets.ModelViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer


# operações de CRUD dos ingredientes
class IngredienteViewSet(ExclusaoProtegidaMixin, viewsets.ModelViewSet):
    queryset = Ingrediente.objects.all()
    serializer_class = IngredienteSerializer