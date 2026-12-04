# MangeFlix — 3 projetos, 1 backend

```
backend/   Django REST Framework + SimpleJWT + SQLite/Postgres   -> repositório mangeflix-backend
web/       Vue 3 + Vite                                          -> repositório mangeflix-web
mobile/    Flutter                                               -> repositório mangeflix-mobile
```
Cada pasta vira **um repositório Git próprio** (a atividade web exige front e back em repositórios distintos),
com branches `main` (produção) e `dev` (desenvolvimento). Cada um já tem `.github/workflows/ci.yml`.

## Ordem de deploy
1. **Backend** (Render/Railway) → anote a URL.
2. **Web** (Vercel/Netlify) com `VITE_API_URL=<url-backend>/api` → anote a URL e coloque em `CORS_ALLOWED_ORIGINS` do backend.
3. **Mobile**: `flutter build apk --release --dart-define=API_URL=<url-backend>/api`.

## Git (para cada pasta)
```bash
git init -b main && git add . && git commit -m "feat: versão inicial"
git branch dev
git remote add origin https://github.com/SEU-USUARIO/NOME-DO-REPO.git
git push -u origin main dev
```
