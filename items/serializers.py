from rest_framework import serializers
from .models import Item
from .models import Observation

class ItemSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source='user.username')
    
    class Meta:
        model = Item
        fields = ['id', 'user', 'titulo', 'descricao', 'tipo', 'local', 'imagem', 'status','categoria', 'data']
        read_only_fields = ['id', 'user', 'data']
        #fields = '__all__'


class ObservationSerializer(serializers.ModelSerializer):
    criada_por = serializers.ReadOnlyField(source='criada_por.username')
    item = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Observation
        fields = ['id', 'item', 'descricao', 'criada_por', 'criada_em']
        read_only_fields = ['id', 'criada_por', 'criada_em']
