# MangeFlix — App Mobile (Flutter)

Telas: Login, Cadastro e Catálogo (`MoviesScreen`, `StatefulWidget`). Consome o mesmo backend Django do site.

## Primeira execução
Este repositório traz `lib/`, `test/` e `pubspec.yaml`. Gere as pastas de plataforma (android/ios) uma vez:
```bash
flutter create . --org br.senai.mange --project-name mangeflix_mobile
flutter pub get
```
> Confira se `lib/main.dart` e `test/widget_test.dart` continuam os seus (o `flutter create` não deve sobrescrevê-los).

**Android — duas edições em `android/app/src/main/AndroidManifest.xml`:**
```xml
<uses-permission android:name="android.permission.INTERNET"/>   <!-- fora da tag <application> -->
<application ... android:usesCleartextTraffic="true">           <!-- só para testar com http:// local -->
```
(Em produção a API usa `https://`, então remova `usesCleartextTraffic`.)

## Apontar para o backend
```bash
# emulador Android + Django local (padrão)
flutter run
# celular físico na mesma rede
flutter run --dart-define=API_URL=http://IP-DO-SEU-PC:8000/api
# backend publicado
flutter run --dart-define=API_URL=https://SEU-BACKEND/api
flutter build apk --release --dart-define=API_URL=https://SEU-BACKEND/api
```

## Estrutura
- `lib/services/api_service.dart` — todas as chamadas HTTP (POST token, POST cadastro, GET filmes), sessão e renovação de token
- `lib/models/movie.dart` — modelo do filme
- `lib/screens/` — login, cadastro, `MoviesScreen`
- `lib/widgets/` — `MovieCard`, `BrandLogo`

## Testes
```bash
flutter analyze && flutter test
```
