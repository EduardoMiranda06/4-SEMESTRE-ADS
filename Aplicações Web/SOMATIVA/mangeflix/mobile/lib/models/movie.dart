/// Filme como devolvido por GET /api/filmes/.
class Movie {
  const Movie({
    required this.id,
    required this.title,
    required this.duration,
    required this.year,
    required this.rating,
    this.posterUrl,
  });

  final int id;
  final String title;
  final String duration;
  final int year;
  final double rating;
  final String? posterUrl;

  factory Movie.fromJson(Map<String, dynamic> json) {
    final image = json['imagem'] as String?;
    return Movie(
      id: json['id'] as int,
      title: json['titulo'] as String,
      duration: (json['duracao'] as String?) ?? '',
      year: json['ano_lancamento'] as int,
      rating: (json['nota'] as num).toDouble(),
      posterUrl: (image == null || image.isEmpty) ? null : image,
    );
  }
}
