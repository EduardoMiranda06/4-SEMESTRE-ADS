from django.db.models import Q
from rest_framework import mixins, status, viewsets
from rest_framework.generics import CreateAPIView
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.views import TokenObtainPairView

from .models import Favorito, Filme
from .serializers import (
    CadastroSerializer, FavoritoSerializer, FilmeSerializer, LoginSerializer,
)


class CadastroView(CreateAPIView):
    serializer_class = CadastroSerializer
    permission_classes = [AllowAny]
    authentication_classes = []

    def create(self, request, *args, **kwargs):
        response = super().create(request, *args, **kwargs)
        response.data = {"detail": "Usuário cadastrado com sucesso.", **response.data}
        return response


class LoginView(TokenObtainPairView):
    serializer_class = LoginSerializer


class FavoritosContextMixin:
    """Injeta no serializer o mapa {filme_id: favorito_id} do usuário logado.
    O usuário vem SEMPRE do token — nunca de um id enviado pelo cliente."""

    def get_serializer_context(self):
        ctx = super().get_serializer_context()
        if self.request and self.request.user.is_authenticated:
            ctx["favoritos_map"] = dict(
                Favorito.objects.filter(usuario=self.request.user).values_list("filme_id", "id")
            )
        return ctx


class FilmeViewSet(FavoritosContextMixin, viewsets.ReadOnlyModelViewSet):
    serializer_class = FilmeSerializer

    def get_queryset(self):
        qs = Filme.objects.all()
        genero = self.request.query_params.get("genero")
        busca = self.request.query_params.get("q")
        if genero:
            qs = qs.filter(genero__iexact=genero)
        if busca:
            qs = qs.filter(Q(titulo__icontains=busca) | Q(sinopse__icontains=busca))
        return qs


class FavoritoViewSet(
    FavoritosContextMixin,
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    mixins.DestroyModelMixin,
    viewsets.GenericViewSet,
):
    serializer_class = FavoritoSerializer

    def get_queryset(self):
        return Favorito.objects.filter(usuario=self.request.user).select_related("filme")

    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)

    def create(self, request, *args, **kwargs):
        response = super().create(request, *args, **kwargs)
        response.status_code = status.HTTP_201_CREATED
        return response
