import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:mangeflix_mobile/models/movie.dart';
import 'package:mangeflix_mobile/widgets/movie_card.dart';

void main() {
  test('Movie.fromJson lê o contrato da API Django', () {
    final m = Movie.fromJson({
      'id': 1,
      'titulo': 'Ponyo',
      'duracao': '2.3 horas',
      'ano_lancamento': 2006,
      'nota': 3.0,
      'imagem': '',
    });
    expect(m.title, 'Ponyo');
    expect(m.year, 2006);
    expect(m.rating, 3.0);
    expect(m.posterUrl, isNull); // imagem vazia vira null (usa ícone de fallback)
  });

  testWidgets('MovieCard mostra título, duração, ano e nota', (tester) async {
    const movie = Movie(
        id: 1, title: 'Vingadores', duration: '3 horas', year: 2012, rating: 5);
    await tester.pumpWidget(
        const MaterialApp(home: Scaffold(body: MovieCard(movie: movie))));
    expect(find.text('Vingadores'), findsOneWidget);
    expect(find.text('3 horas'), findsOneWidget);
    expect(find.text('2012'), findsOneWidget);
    expect(find.text('5.0'), findsOneWidget);
  });
}
