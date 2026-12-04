import 'package:flutter/material.dart';

import 'screens/login_screen.dart';
import 'screens/movies_screen.dart';
import 'screens/register_screen.dart';
import 'services/api_service.dart';
import 'theme.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  final logged = await ApiService.shared.hasSession();
  runApp(MangeFlixApp(initialRoute: logged ? '/movies' : '/login'));
}

class MangeFlixApp extends StatelessWidget {
  const MangeFlixApp({super.key, required this.initialRoute});

  final String initialRoute;

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'MangeFlix',
      debugShowCheckedModeBanner: false,
      theme: buildTheme(),
      initialRoute: initialRoute,
      routes: {
        '/login': (_) => const LoginScreen(),
        '/register': (_) => const RegisterScreen(),
        '/movies': (_) => const MoviesScreen(),
      },
    );
  }
}
