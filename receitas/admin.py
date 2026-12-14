from django.contrib import admin
from .models import Receita

@admin.register(Receita)
class ReceitaAdmin(admin.ModelAdmin):
    list_display = "titulo", "dificuldade", "curtidas"
    list_filter = "titulo", "dificuldade", "curtidas"
    search_fields = "titulo",
# Register your models here.
