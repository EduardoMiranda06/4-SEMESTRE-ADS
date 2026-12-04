import 'package:flutter/material.dart';

import '../models/movie.dart';
import '../theme.dart';

class MovieCard extends StatelessWidget {
  const MovieCard({super.key, required this.movie});

  final Movie movie;

  @override
  Widget build(BuildContext context) {
    return Card(
      color: AppColors.superficie,
      margin: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
      clipBehavior: Clip.antiAlias,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(12),
        side: const BorderSide(color: AppColors.borda, width: 2),
      ),
      child: IntrinsicHeight(
        child: Row(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            SizedBox(width: 100, child: _Poster(url: movie.posterUrl, title: movie.title)),
            Expanded(
              child: Padding(
                padding: const EdgeInsets.all(14),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  mainAxisAlignment: MainAxisAlignment.center,
                  children: [
                    Text(
                      movie.title,
                      maxLines: 2,
                      overflow: TextOverflow.ellipsis,
                      style: const TextStyle(
                          fontSize: 18,
                          fontWeight: FontWeight.w700,
                          color: AppColors.ingresso),
                    ),
                    const SizedBox(height: 10),
                    _Info(icon: Icons.schedule, text: movie.duration.isEmpty ? '—' : movie.duration),
                    const SizedBox(height: 4),
                    _Info(icon: Icons.calendar_today_outlined, text: '${movie.year}'),
                    const SizedBox(height: 4),
                    Row(children: [
                      const Icon(Icons.star, size: 18, color: AppColors.ambar),
                      const SizedBox(width: 6),
                      Text(movie.rating.toStringAsFixed(1),
                          style: const TextStyle(
                              color: AppColors.ambar, fontWeight: FontWeight.w700)),
                    ]),
                  ],
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}

class _Info extends StatelessWidget {
  const _Info({required this.icon, required this.text});
  final IconData icon;
  final String text;

  @override
  Widget build(BuildContext context) {
    return Row(children: [
      Icon(icon, size: 16, color: AppColors.apagado),
      const SizedBox(width: 6),
      Flexible(
        child: Text(text,
            overflow: TextOverflow.ellipsis,
            style: const TextStyle(color: AppColors.apagado)),
      ),
    ]);
  }
}

class _Poster extends StatelessWidget {
  const _Poster({required this.url, required this.title});
  final String? url;
  final String title;

  Widget _fallback() => Container(
        color: const Color(0xFF0C0709),
        alignment: Alignment.center,
        padding: const EdgeInsets.all(8),
        child: const Icon(Icons.movie_outlined, size: 36, color: AppColors.apagado),
      );

  @override
  Widget build(BuildContext context) {
    if (url == null) return _fallback();
    return Image.network(
      url!,
      fit: BoxFit.cover,
      semanticLabel: 'Pôster de $title',
      errorBuilder: (_, __, ___) => _fallback(),
      loadingBuilder: (context, child, progress) => progress == null
          ? child
          : const Center(child: CircularProgressIndicator(strokeWidth: 2)),
    );
  }
}
