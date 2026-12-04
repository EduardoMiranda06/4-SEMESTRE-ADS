/// URL base da API. Troque sem mexer no código:
///   flutter run --dart-define=API_URL=https://mangeflix-api.onrender.com/api
/// Padrão: emulador Android acessando o Django rodando no seu PC.
/// (iOS Simulator: http://127.0.0.1:8000/api | celular físico: http://IP-DO-PC:8000/api)
class AppConfig {
  static const String apiBaseUrl = String.fromEnvironment(
    'API_URL',
    defaultValue: 'http://10.0.2.2:8000/api',
  );
}
