from rest_framework import serializers
from .models import Receita
from .models.autor import Autor
from .models.categoria import Categoria
from .models.ingrediente import Ingrediente
from .models.ingrediente_receita import Ingrediente_Receita
from django.db import transaction


class IngredienteReceitaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ingrediente_Receita
        fields = [
            'ingrediente',
            'quantidade',
            'unidade',
        ]


class ReceitaSerializer(serializers.ModelSerializer):

    ingredientes = IngredienteReceitaSerializer(
        source='ingrediente_receita_set',
        many=True
    )

    # Aqui foi definido o model e os campos que estão sendo utilizados pela API
    class Meta:
        model = Receita
        fields = [
            'id',
            'autor',
            'categoria',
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

        # Vai impedir ingredientes duplicados na mesma receita
    def validate_ingredientes(self, value):
        for item in value:
            if not all(campo in item for campo in (
                'ingrediente', 'quantidade', 'unidade'
            )):
                raise serializers.ValidationError(
                    "Informe o ingrediente, a quantidade e a unidade."
                )
        ingredientes = [
            item['ingrediente'].pk for item in value
        ]
        if len(ingredientes) != len(set(ingredientes)):
            raise serializers.ValidationError(
                "Não é permitido repetir ingredientes na mesma receita."
            )

        return value

    # Cria a receita e seus relacionamentos
    @transaction.atomic
    def create(self, validated_data):
        ingredientes = validated_data.pop(
            'ingrediente_receita_set'
        )

        receita = Receita.objects.create(**validated_data)

        for ingrediente in ingredientes:
            Ingrediente_Receita.objects.create(
                receita=receita,
                **ingrediente
            )

        return receita

    # Atualiza a receita e seus ingredientes
    @transaction.atomic
    def update(self, instance, validated_data):
        ingredientes = validated_data.pop(
            'ingrediente_receita_set', None
        )

        instance = super().update(instance, validated_data)

        if ingredientes is not None:
            Ingrediente_Receita.objects.filter(
                receita=instance
            ).delete()

            for ingrediente in ingredientes:
                Ingrediente_Receita.objects.create(
                    receita=instance,
                    **ingrediente
                )

        return instance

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
