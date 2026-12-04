# MangeFlix — Frontend Web (Vue 3 + Vite)

Telas: `LoginView`, `CadastroView`, `FilmesView`, `FavoritosView`; componentes `Navbar` e `FilmeCard`.
Vue Router (rotas protegidas), Axios (com renovação automática do token), layout responsivo.

## Rodar
```bash
cp .env.example .env     # VITE_API_URL = URL do backend, terminando em /api
npm install
npm run dev              # http://localhost:5173  (backend em http://localhost:8000)
```
Backend local precisa estar rodando. Em dev o CORS já está liberado (`DJANGO_DEBUG=True`).

## Testes E2E (Playwright)
```bash
npx playwright install chromium
npm run test:e2e
```
Os testes simulam a API (`page.route`), então rodam sem backend (inclusive no GitHub Actions).

## Deploy (Vercel / Netlify)
- Build: `npm run build` • Saída: `dist`
- Defina `VITE_API_URL=https://SEU-BACKEND/api` nas variáveis do host **antes** do build.
- `vercel.json` e `public/_redirects` já tratam o roteamento SPA.
- Depois do deploy, coloque a URL do front em `CORS_ALLOWED_ORIGINS` no backend.
