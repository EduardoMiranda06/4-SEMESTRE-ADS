from django.contrib.auth import get_user_model
from django.core.management import call_command
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Favorito, Filme

User = get_user_model()
SENHA = "Senha#Forte2026"


class BaseTest(APITestCase):
    def setUp(self):
        self.filmes = [
            Filme.objects.create(titulo=f"Filme {i}", genero="Ação", ano_lancamento=2000 + i, nota=4)
            for i in range(3)
        ]
        self.ana = User.objects.create_user("ana", "ana@mange.com", SENHA)
        self.beto = User.objects.create_user("beto", "beto@mange.com", SENHA)

    def login(self, user):
        token = self.client.post("/api/login/", {"username": user.username, "password": SENHA}).data["access"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")


class CadastroTests(APITestCase):
    payload = {"username": "carla", "email": "carla@mange.com", "password": SENHA, "password2": SENHA}

    def test_cadastro_ok_nas_duas_rotas(self):
        for url, body in (("/api/cadastro/", self.payload),
                          ("/api/usuarios/cadastro/", {**self.payload, "username": "dani", "email": "d@m.com"})):
            r = self.client.post(url, body)
            self.assertEqual(r.status_code, 201, r.data)
            self.assertNotIn("password", r.data)
        self.assertTrue(User.objects.get(username="carla").check_password(SENHA))  # senha com hash

    def test_senhas_diferentes(self):
        r = self.client.post("/api/cadastro/", {**self.payload, "password2": "outra"})
        self.assertEqual(r.status_code, 400)
        self.assertIn("password2", r.data)

    def test_email_duplicado(self):
        self.client.post("/api/cadastro/", self.payload)
        r = self.client.post("/api/cadastro/", {**self.payload, "username": "outra"})
        self.assertEqual(r.status_code, 400)
        self.assertIn("email", r.data)

    def test_senha_fraca(self):
        r = self.client.post("/api/cadastro/", {**self.payload, "password": "123", "password2": "123"})
        self.assertEqual(r.status_code, 400)


class LoginTests(BaseTest):
    def test_login_por_usuario_e_por_email_e_rota_token(self):
        for url, ident in (("/api/login/", "ana"), ("/api/login/", "ana@mange.com"), ("/api/token/", "ana")):
            r = self.client.post(url, {"username": ident, "password": SENHA})
            self.assertEqual(r.status_code, 200, r.data)
            self.assertIn("access", r.data)
            self.assertEqual(r.data["usuario"]["username"], "ana")

    def test_credenciais_invalidas(self):
        r = self.client.post("/api/login/", {"username": "ana", "password": "errada"})
        self.assertEqual(r.status_code, 401)


class FilmesTests(BaseTest):
    def test_exige_autenticacao(self):
        self.assertEqual(self.client.get("/api/filmes/").status_code, 401)

    def test_lista_e_detalhe(self):
        self.login(self.ana)
        r = self.client.get("/api/filmes/")
        self.assertEqual(len(r.data), 3)
        self.assertFalse(r.data[0]["favoritado"])
        self.assertEqual(self.client.get(f"/api/filmes/{self.filmes[0].id}/").status_code, 200)

    def test_filtro_genero(self):
        Filme.objects.create(titulo="Comédia X", genero="Comédia", ano_lancamento=2020)
        self.login(self.ana)
        self.assertEqual(len(self.client.get("/api/filmes/?genero=Comédia").data), 1)


class FavoritosTests(BaseTest):
    def test_fluxo_completo(self):
        self.login(self.ana)
        r = self.client.post("/api/favoritos/", {"filme_id": self.filmes[0].id})
        self.assertEqual(r.status_code, 201, r.data)
        fav_id = r.data["id"]
        lista = self.client.get("/api/filmes/").data
        marcado = [f for f in lista if f["favoritado"]]
        self.assertEqual(len(marcado), 1)
        self.assertEqual(marcado[0]["favorito_id"], fav_id)
        self.assertEqual(len(self.client.get("/api/favoritos/").data), 1)
        self.assertEqual(self.client.delete(f"/api/favoritos/{fav_id}/").status_code, 204)
        self.assertEqual(len(self.client.get("/api/favoritos/").data), 0)

    def test_nao_duplica(self):
        self.login(self.ana)
        self.client.post("/api/favoritos/", {"filme_id": self.filmes[0].id})
        r = self.client.post("/api/favoritos/", {"filme_id": self.filmes[0].id})
        self.assertEqual(r.status_code, 400)
        self.assertEqual(Favorito.objects.count(), 1)

    def test_isolamento_entre_usuarios(self):
        Favorito.objects.create(usuario=self.beto, filme=self.filmes[1])
        self.login(self.ana)
        self.assertEqual(len(self.client.get("/api/favoritos/").data), 0)
        fav = Favorito.objects.get(usuario=self.beto)
        self.assertEqual(self.client.delete(f"/api/favoritos/{fav.id}/").status_code, 404)
        self.assertTrue(Favorito.objects.filter(pk=fav.pk).exists())

    def test_ignora_usuario_enviado_pelo_cliente(self):
        self.login(self.ana)
        r = self.client.post("/api/favoritos/", {"filme_id": self.filmes[0].id, "usuario": self.beto.id})
        self.assertEqual(r.status_code, 201)
        self.assertEqual(Favorito.objects.get().usuario, self.ana)

    def test_exige_autenticacao(self):
        self.assertEqual(self.client.get("/api/favoritos/").status_code, 401)
        self.assertEqual(self.client.post("/api/favoritos/", {"filme_id": 1}).status_code, 401)


class SeedTests(APITestCase):
    def test_seed_idempotente_com_10_filmes(self):
        call_command("seed_filmes", verbosity=0)
        call_command("seed_filmes", verbosity=0)
        self.assertGreaterEqual(Filme.objects.count(), 10)
