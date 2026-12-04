from django.urls import include, path
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView

from .views import CadastroView, FavoritoViewSet, FilmeViewSet, LoginView

router = DefaultRouter()
router.register("filmes", FilmeViewSet, basename="filme")
router.register("favoritos", FavoritoViewSet, basename="favorito")

urlpatterns = [
    # Contrato da atividade WEB (Vue)
    path("cadastro/", CadastroView.as_view(), name="cadastro"),
    path("login/", LoginView.as_view(), name="login"),
    # Contrato da atividade MOBILE (Flutter) -> mesma lógica, rotas pedidas no enunciado
    path("usuarios/cadastro/", CadastroView.as_view(), name="usuarios-cadastro"),
    path("token/", LoginView.as_view(), name="token"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token-refresh"),
    path("", include(router.urls)),
]
