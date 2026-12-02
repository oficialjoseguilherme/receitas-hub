from django.contrib import admin
from django.urls import path, include


urlpatterns = [
    path('admin/', admin.site.urls),

    # Direciona as requisições da API para as rotas de receitas
    path('api/', include('receitas.urls')),
]