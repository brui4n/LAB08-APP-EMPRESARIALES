from rest_framework import serializers
from .models import Serie, Categoria

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ('id', 'nombre', 'descripcion')

class SerieSerializer(serializers.ModelSerializer):
    category = CategoriaSerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset = Categoria.objects.all(), source='category', write_only=True
    )
    class Meta:
        model = Serie
        fields = ('id', 'name', 'release_date', 'rating', 'category', 'category_id')