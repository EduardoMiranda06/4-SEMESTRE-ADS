# MangeFlix — Backend (Django REST Framework)

API única que atende o **app Flutter** (atividade mobile) e o **frontend Vue.js** (atividade web).

## Endpoints

| Método | Rota | Auth | Descrição |
|---|---|---|---|
| POST | `/api/cadastro/` **ou** `/api/usuarios/cadastro/` | não | Cadastra usuário (`username`, `email`, `password`, `password2`) |
| POST | `/api/login/` **ou** `/api/token/` | não | Login por usuário **ou e-mail** → `access`, `refresh`, `usuario` |
| POST | `/api/token/refresh/` | não | Renova o `access` com o `refresh` |
| GET | `/api/filmes/` | JWT | Lista filmes (`?genero=Ação`, `?q=texto`). Cada filme traz `favoritado` e `favorito_id` do usuário logado |
| GET | `/api/filmes/{id}/` | JWT | Detalhe do filme |
| GET | `/api/favoritos/` | JWT | Favoritos do usuário logado |
| POST | `/api/favoritos/` | JWT | Body `{"filme_id": 1}`. Duplicado → 400 |
| DELETE | `/api/favoritos/{id}/` | JWT | Remove favorito (só os seus; de outro usuário → 404) |

As duas rotas de cadastro/login existem porque os enunciados usam nomes diferentes; a lógica é a mesma.
O usuário dos favoritos vem **sempre do token**, nunca do corpo da requisição.

## Passo a passo (base do relatório)

### 1. Ambiente virtual e dependências
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```
Pacotes: Django, djangorestframework, djangorestframework-simplejwt (JWT), django-cors-headers (CORS p/ o Vue), whitenoise + gunicorn (deploy), dj-database-url.

### 2. Banco de dados
SQLite por padrão (`db.sqlite3`). Em produção defina `DATABASE_URL` (veja *Deploy*).
```bash
python manage.py migrate
python manage.py seed_filmes     # importa o filmes.json + completa para 13 filmes (idempotente)
python manage.py createsuperuser # opcional: acessar /admin/
```

### 3. Estrutura do código (`api/`)
- `models.py` — `Filme` e `Favorito` (restrição única usuário+filme). Usuário = `auth.User` nativo do Django (senha com hash).
- `serializers.py` — cadastro (valida e-mail único, senhas iguais e força da senha), login (usuário ou e-mail), filme, favorito.
- `views.py` — `CadastroView`, `LoginView`, `FilmeViewSet` (somente leitura), `FavoritoViewSet`.
- `urls.py` — rotas e *routers*. `management/commands/seed_filmes.py` — importação do JSON.

### 4. Autenticação
JWT via Simple JWT. `REST_FRAMEWORK` define `IsAuthenticated` como padrão; só cadastro/login são públicos. Access token vale 1 h, refresh 7 dias.

### 5. Executar e testar
```bash
python manage.py runserver 0.0.0.0:8000
python manage.py test            # 15 testes: cadastro, login, filmes, favoritos, isolamento entre usuários, seed
```
Teste manual:
```bash
curl -X POST localhost:8000/api/usuarios/cadastro/ -H "Content-Type: application/json" \
  -d '{"username":"ana","email":"ana@mange.com","password":"Senha#Forte2026","password2":"Senha#Forte2026"}'
curl -X POST localhost:8000/api/token/ -H "Content-Type: application/json" \
  -d '{"username":"ana","password":"Senha#Forte2026"}'
curl localhost:8000/api/filmes/ -H "Authorization: Bearer <access>"
```

## Variáveis de ambiente
Veja `.env.example`. Em produção `DJANGO_SECRET_KEY` é obrigatória (o app não sobe sem ela).

## Deploy (ex.: Render, Railway)
- **Build:** `./build.sh`  •  **Start:** `gunicorn config.wsgi` (o `Procfile` já tem)
- Configure as variáveis do `.env.example` no painel. `CORS_ALLOWED_ORIGINS` = URL do frontend Vue.
- **Importante:** SQLite em disco efêmero (planos grátis) **apaga usuários e favoritos a cada deploy/restart**. Para a demo isso pode servir, já que o `build.sh` repopula os filmes; para guardar dados de verdade, crie um Postgres no host e defina `DATABASE_URL` (o código já suporta; adicione `psycopg2-binary` ao `requirements.txt`).
