from django.contrib import admin
from .models import Receita

@admin.register(Receita)
class ReceitaAdmin(admin.ModelAdmin):
    list_display = "titulo","ingredientes", "dificuldade", "curtidas"
    list_filter = "titulo", "dificuldade", "curtidas"
    search_fields = "titulo", "ingredientes"
# Register your models here.
