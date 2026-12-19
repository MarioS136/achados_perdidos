from rest_framework import serializers
from .models import User
from .services import validar_estudante, hash_bi

class RegisterSerializer(serializers.ModelSerializer):
    bi = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'numero_estudante', 'bi']

    def create(self, validated_data):
        bi = validated_data.pop('bi')
        numero = validated_data['numero_estudante']

        #chamando API para validação
        resultado = validar_estudante(numero, bi)
        if not resultado.get("valido"):
            raise serializers.ValidationError("Estudante não pertence à instituição")

        #criar usuario
        user = User(
            username=validated_data['username'],
            email=validated_data['email'],
            numero_estudante=numero,
            curso=resultado.get("curso"),
            bi_hash=hash_bi(bi),
            is_validated=True
        )

        user.set_password(validated_data['password'])
        user.save()

        return user
    
class UserListSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
            'bi',
            'numero_estudante',
            'curso',
            'is_validated'
        ]