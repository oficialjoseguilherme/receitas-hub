from rest_framework import serializers
from .models import Receita
from .models.autor import Autor
from .models.categoria import Categoria
from .models.ingrediente import Ingrediente


class ReceitaSerializer(serializers.ModelSerializer):

    # Aqui foi definido o model e os campos que estão sendo utilizados pela API
    class Meta:
        model = Receita
        fields = [
            'id',
            'titulo',
            'ingredientes',
            'modo_preparo',
            'tempo_preparo_min',
            'porcoes',
            'dificuldade',
            'curtidas',
            'criado_em',
            'eh_vegetariano',
        ]
        #aqui as curtidas serão alterados pela rota de curtir
        read_only_fields = ['id', 'curtidas'] 

    # Valida o tempo de preparo
    def validate_tempo_preparo_min(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "O tempo de preparo deve ser maior que zero."
            )
        return value

    # Valida a quantidade de porções
    def validate_porcoes(self, value):
        if value < 1 or value > 50:
            raise serializers.ValidationError(
                "A quantidade de porções deve estar entre 1 e 50."
            )
        return value

    #responsável pelos dados dos autores
class AutorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Autor
        fields = [
            'id',
            'nome',
            'email',
            'biografia',
            'data_cadastro',
        ]
        read_only_fields = ['id', 'data_cadastro']


# Responsável pelos dados das categorias
class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = [
            'id',
            'nome',
            'descricao',
            'ativa',
            'ordem_exibicao',
        ]
        read_only_fields = ['id']


# dados dos ingredientes
class IngredienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ingrediente
        fields = [
            'id',
            'nome',
            'unidade_padrao',
            'calorias_por_100g',
            'eh_alergenico',
        ]
        read_only_fields = ['id']
