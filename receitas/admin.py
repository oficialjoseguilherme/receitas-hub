from django.contrib import admin
from .models import Receita
from .models.autor import Autor
from .models.categoria import Categoria
from .models.ingrediente import Ingrediente
from .models.ingrediente_receita import Ingrediente_Receita

class IngredienteReceitaInline(admin.TabularInline):
    model = Ingrediente_Receita
    extra = 1


@admin.register(Receita)
class ReceitaAdmin(admin.ModelAdmin):
    list_display = "titulo", "autor", "categoria", "dificuldade", "curtidas"
    list_filter = "categoria", "autor", "dificuldade", "eh_vegetariano"
    search_fields = "titulo",
    inlines = [IngredienteReceitaInline]

@admin.register(Autor)
class AutorAdmin(admin.ModelAdmin):
    list_display = "nome", "email", 'data_cadastro'
    list_filter = "data_cadastro",
    search_fields = "nome", "email"

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = "nome", "ativa", "ordem_exibicao"
    list_filter = "ativa",
    search_fields = "nome", "descricao"

@admin.register(Ingrediente)
class IngredienteAdmin(admin.ModelAdmin):
    list_display = "nome", "unidade_padrao", "calorias_por_100g", "eh_alergenico"
    list_filter = "unidade_padrao", "eh_alergenico"
    search_fields = "nome",

@admin.register(Ingrediente_Receita)
class IngredienteReceitaAdmin(admin.ModelAdmin):
    list_display = "receita", "ingrediente", "quantidade", "unidade",
    list_filter = "receita", "ingrediente",
    search_fields = "receita__titulo", "ingrediente__nome"