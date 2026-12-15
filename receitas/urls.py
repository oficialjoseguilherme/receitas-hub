from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import ReceitaViewSet, resumo_receitas
from .views import AutorViewSet, CategoriaViewSet, IngredienteViewSet

router = DefaultRouter()
router.register(r'receitas', ReceitaViewSet, basename='receita')
router.register(r'autores', AutorViewSet, basename='autor')
router.register(r'categorias', CategoriaViewSet, basename='categoria')
router.register(r'ingredientes', IngredienteViewSet, basename='ingrediente')

urlpatterns = [
    path('receitas/resumo/', resumo_receitas, name='resumo-receitas'),
] + router.urls