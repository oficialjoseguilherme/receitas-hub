from rest_framework.routers import DefaultRouter
from .views import ReceitaViewSet


# Vai registra automaticamente as rotas do CRUD de receitas
router = DefaultRouter()
router.register(r'receitas', ReceitaViewSet, basename='receita')

urlpatterns = router.urls