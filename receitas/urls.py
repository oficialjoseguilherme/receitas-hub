from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import ReceitaViewSet, resumo_receitas

router = DefaultRouter()
router.register(r'receitas', ReceitaViewSet, basename='receita')

urlpatterns = [
    path('receitas/resumo/', resumo_receitas, name='resumo-receitas'),
] + router.urls