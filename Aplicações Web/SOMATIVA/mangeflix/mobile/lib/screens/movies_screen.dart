import 'package:flutter/material.dart';

import '../models/movie.dart';
import '../services/api_service.dart';
import '../theme.dart';
import '../widgets/brand_logo.dart';
import '../widgets/movie_card.dart';

/// Tela do catálogo. Busca os filmes na API toda vez que é criada (initState),
/// inclusive depois de reiniciar o app, e permite puxar para atualizar.
class MoviesScreen extends StatefulWidget {
  const MoviesScreen({super.key, this.api});

  /// Permite injetar uma API falsa nos testes.
  final ApiService? api;

  @override
  State<MoviesScreen> createState() => _MoviesScreenState();
}

class _MoviesScreenState extends State<MoviesScreen> {
  late final ApiService _api = widget.api ?? ApiService.shared;
  List<Movie> _movies = [];
  bool _loading = true;
  String? _error;

  @override
  void initState() {
    super.initState();
    _load();
  }

  Future<void> _load() async {
    setState(() {
      _loading = true;
      _error = null;
    });
    try {
      final movies = await _api.fetchMovies();
      if (!mounted) return;
      setState(() {
        _movies = movies;
        _loading = false;
      });
    } on ApiException catch (e) {
      if (!mounted) return;
      if (e.statusCode == 401) {
        await _logout();
        return;
      }
      setState(() {
        _error = e.message;
        _loading = false;
      });
    }
  }

  Future<void> _logout() async {
    await _api.logout();
    if (!mounted) return;
    Navigator.pushReplacementNamed(context, '/login');
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const BrandLogo(size: 26),
        centerTitle: false,
        actions: [
          IconButton(
            tooltip: 'Sair',
            icon: const Icon(Icons.logout),
            onPressed: _logout,
          ),
        ],
      ),
      body: _buildBody(),
    );
  }

  Widget _buildBody() {
    if (_loading) {
      return const Center(child: CircularProgressIndicator());
    }
    if (_error != null) {
      return Center(
        child: Padding(
          padding: const EdgeInsets.all(24),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              const Icon(Icons.cloud_off, size: 48, color: AppColors.apagado),
              const SizedBox(height: 12),
              Text(_error!,
                  textAlign: TextAlign.center,
                  style: const TextStyle(color: Color(0xFFFF8A84))),
              const SizedBox(height: 16),
              FilledButton(
                onPressed: _load,
                style: FilledButton.styleFrom(minimumSize: const Size(180, 46)),
                child: const Text('Tentar de novo'),
              ),
            ],
          ),
        ),
      );
    }
    if (_movies.isEmpty) {
      return const Center(
          child: Text('Nenhum filme disponível no momento.',
              style: TextStyle(color: AppColors.apagado)));
    }
    return RefreshIndicator(
      onRefresh: _load,
      child: Center(
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 720),
          child: ListView.builder(
            padding: const EdgeInsets.symmetric(vertical: 8),
            itemCount: _movies.length,
            itemBuilder: (_, i) => MovieCard(movie: _movies[i]),
          ),
        ),
      ),
    );
  }
}
