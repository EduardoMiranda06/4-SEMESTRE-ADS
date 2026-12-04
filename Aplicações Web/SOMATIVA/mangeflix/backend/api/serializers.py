from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from .models import Favorito, Filme

User = get_user_model()


class CadastroSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(required=True)
    password = serializers.CharField(write_only=True, style={"input_type": "password"})
    password2 = serializers.CharField(write_only=True, required=False, allow_blank=True)

    class Meta:
        model = User
        fields = ("id", "username", "email", "password", "password2")

    def validate_email(self, value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError("Já existe uma conta com este e-mail.")
        return value.lower()

    def validate(self, attrs):
        password2 = attrs.pop("password2", "")
        if password2 and password2 != attrs["password"]:
            raise serializers.ValidationError({"password2": "As senhas não coincidem."})
        candidate = User(username=attrs.get("username", ""), email=attrs.get("email", ""))
        try:
            validate_password(attrs["password"], candidate)
        except Exception as exc:  # DjangoValidationError -> lista de mensagens
            raise serializers.ValidationError({"password": list(exc.messages)})
        return attrs

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class LoginSerializer(TokenObtainPairSerializer):
    """Aceita usuário OU e-mail no campo `username` e devolve também os dados do usuário."""

    def validate(self, attrs):
        ident = attrs.get(self.username_field, "")
        if "@" in ident:
            user = User.objects.filter(email__iexact=ident).first()
            if user:
                attrs[self.username_field] = user.get_username()
        data = super().validate(attrs)
        data["usuario"] = {
            "id": self.user.id,
            "username": self.user.get_username(),
            "email": self.user.email,
        }
        return data


class FilmeSerializer(serializers.ModelSerializer):
    nota = serializers.FloatField(read_only=True)
    favoritado = serializers.SerializerMethodField()
    favorito_id = serializers.SerializerMethodField()

    class Meta:
        model = Filme
        fields = (
            "id", "titulo", "sinopse", "genero", "ano_lancamento",
            "duracao", "nota", "imagem", "favoritado", "favorito_id",
        )

    def get_favorito_id(self, obj):
        return self.context.get("favoritos_map", {}).get(obj.id)

    def get_favoritado(self, obj):
        return obj.id in self.context.get("favoritos_map", {})


class FavoritoSerializer(serializers.ModelSerializer):
    filme_id = serializers.PrimaryKeyRelatedField(
        queryset=Filme.objects.all(), source="filme", write_only=True
    )
    filme = FilmeSerializer(read_only=True)

    class Meta:
        model = Favorito
        fields = ("id", "filme", "filme_id", "data_favoritado")
        read_only_fields = ("id", "data_favoritado")

    def validate(self, attrs):
        usuario = self.context["request"].user
        if Favorito.objects.filter(usuario=usuario, filme=attrs["filme"]).exists():
            raise serializers.ValidationError("Este filme já está nos seus favoritos.")
        return attrs
