// E2E do fluxo completo: login -> catálogo -> favoritar -> favoritos -> logout.
// A API é simulada com page.route, então o teste roda sem backend (ideal para CI).
import { test, expect } from '@playwright/test'

const API = 'http://localhost:8000/api'

test('login, favoritar, ver favoritos e sair', async ({ page }) => {
  let favorito = null
  const filme = { id: 1, titulo: 'Interestelar', genero: 'Ficção científica', ano_lancamento: 2014, duracao: '2h 49min', nota: 4.8, imagem: '', sinopse: 'Viagem espacial.' }

  await page.route(`${API}/login/`, (r) => r.fulfill({ json: { access: 'a', refresh: 'r', usuario: { username: 'ana' } } }))
  await page.route(`${API}/filmes/`, (r) => r.fulfill({ json: [{ ...filme, favoritado: !!favorito, favorito_id: favorito }] }))
  await page.route(`${API}/favoritos/`, (r) => {
    if (r.request().method() === 'POST') { favorito = 7; return r.fulfill({ status: 201, json: { id: 7, filme } }) }
    return r.fulfill({ json: favorito ? [{ id: 7, filme }] : [] })
  })

  await page.goto('/')
  await expect(page).toHaveURL(/\/login/)
  await page.getByLabel('Usuário ou e-mail').fill('ana')
  await page.getByLabel('Senha').fill('Senha#Forte2026')
  await page.getByRole('button', { name: 'Entrar' }).click()

  await expect(page.getByRole('heading', { name: 'Interestelar' })).toBeVisible()
  await page.getByRole('button', { name: 'Adicionar aos favoritos' }).click()
  await expect(page.getByText('Favorito', { exact: true })).toBeVisible()

  await page.getByRole('link', { name: 'Meus favoritos' }).click()
  await expect(page.getByRole('heading', { name: 'Interestelar' })).toBeVisible()

  await page.getByRole('button', { name: 'Sair' }).click()
  await expect(page).toHaveURL(/\/login/)
})

test('rota protegida redireciona para o login', async ({ page }) => {
  await page.goto('/favoritos')
  await expect(page).toHaveURL(/\/login/)
})
