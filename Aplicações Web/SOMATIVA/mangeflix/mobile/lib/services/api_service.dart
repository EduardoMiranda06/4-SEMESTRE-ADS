import 'dart:async';
import 'dart:convert';

import 'package:http/http.dart' as http;
import 'package:shared_preferences/shared_preferences.dart';

import '../config.dart';
import '../models/movie.dart';

class ApiException implements Exception {
  ApiException(this.message, [this.statusCode]);
  final String message;
  final int? statusCode;

  @override
  String toString() => message;
}

/// Toda a comunicação HTTP com o backend Django fica aqui (separada das telas).
class ApiService {
  ApiService({http.Client? client}) : _client = client ?? http.Client();

  static final ApiService shared = ApiService();

  final http.Client _client;
  static const _accessKey = 'access_token';
  static const _refreshKey = 'refresh_token';

  Uri _uri(String path) => Uri.parse('${AppConfig.apiBaseUrl}$path');

  Map<String, String> _headers([String? token]) => {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        if (token != null) 'Authorization': 'Bearer $token',
      };

  Future<http.Response> _send(Future<http.Response> Function() call) async {
    try {
      return await call().timeout(const Duration(seconds: 15));
    } on TimeoutException {
      throw ApiException('O servidor demorou para responder. Tente novamente.');
    } catch (_) {
      throw ApiException(
          'Não foi possível conectar ao servidor. Verifique sua conexão.');
    }
  }

  String _errorFrom(http.Response r, String fallback) {
    try {
      final body = jsonDecode(utf8.decode(r.bodyBytes));
      if (body is Map) {
        if (body['detail'] is String) return body['detail'] as String;
        for (final v in body.values) {
          if (v is List && v.isNotEmpty) return v.first.toString();
          if (v is String) return v;
        }
      }
    } catch (_) {}
    return fallback;
  }

  // ---------- sessão ----------
  Future<bool> hasSession() async {
    final prefs = await SharedPreferences.getInstance();
    return prefs.getString(_accessKey) != null;
  }

  Future<void> logout() async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.remove(_accessKey);
    await prefs.remove(_refreshKey);
  }

  // ---------- POST /api/token/ ----------
  Future<void> login(String username, String password) async {
    final r = await _send(() => _client.post(
          _uri('/token/'),
          headers: _headers(),
          body: jsonEncode({'username': username, 'password': password}),
        ));
    if (r.statusCode == 200) {
      final data = jsonDecode(r.body) as Map<String, dynamic>;
      final prefs = await SharedPreferences.getInstance();
      await prefs.setString(_accessKey, data['access'] as String);
      await prefs.setString(_refreshKey, data['refresh'] as String);
      return;
    }
    if (r.statusCode == 401) {
      throw ApiException('Usuário ou senha incorretos.', 401);
    }
    throw ApiException(
        _errorFrom(r, 'Não foi possível entrar agora.'), r.statusCode);
  }

  // ---------- POST /api/usuarios/cadastro/ ----------
  Future<void> register({
    required String username,
    required String email,
    required String password,
    required String password2,
  }) async {
    final r = await _send(() => _client.post(
          _uri('/usuarios/cadastro/'),
          headers: _headers(),
          body: jsonEncode({
            'username': username,
            'email': email,
            'password': password,
            'password2': password2,
          }),
        ));
    if (r.statusCode == 201) return;
    throw ApiException(
        _errorFrom(r, 'Não foi possível criar a conta.'), r.statusCode);
  }

  Future<bool> _refresh() async {
    final prefs = await SharedPreferences.getInstance();
    final refresh = prefs.getString(_refreshKey);
    if (refresh == null) return false;
    try {
      final r = await _send(() => _client.post(
            _uri('/token/refresh/'),
            headers: _headers(),
            body: jsonEncode({'refresh': refresh}),
          ));
      if (r.statusCode != 200) return false;
      final data = jsonDecode(r.body) as Map<String, dynamic>;
      await prefs.setString(_accessKey, data['access'] as String);
      return true;
    } on ApiException {
      return false;
    }
  }

  // ---------- GET /api/filmes/ ----------
  Future<List<Movie>> fetchMovies() async {
    Future<http.Response> request() async {
      final prefs = await SharedPreferences.getInstance();
      final token = prefs.getString(_accessKey);
      if (token == null) throw ApiException('Faça login para continuar.', 401);
      return _send(() => _client.get(_uri('/filmes/'), headers: _headers(token)));
    }

    var r = await request();
    if (r.statusCode == 401 && await _refresh()) {
      r = await request(); // token expirado: renova e tenta de novo
    }
    if (r.statusCode == 401) {
      throw ApiException('Sua sessão expirou. Entre novamente.', 401);
    }
    if (r.statusCode != 200) {
      throw ApiException(
          'Não foi possível carregar os filmes (erro ${r.statusCode}).',
          r.statusCode);
    }
    final list = jsonDecode(utf8.decode(r.bodyBytes)) as List<dynamic>;
    return list.map((e) => Movie.fromJson(e as Map<String, dynamic>)).toList();
  }
}
