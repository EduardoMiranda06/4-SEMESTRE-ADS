import 'package:flutter/material.dart';

class AppColors {
  static const carpete = Color(0xFF140D10);
  static const superficie = Color(0xFF231519);
  static const borda = Color(0xFF3A2429);
  static const marquise = Color(0xFFE5322D);
  static const ingresso = Color(0xFFF6EFE6);
  static const apagado = Color(0xFFB3A39B);
  static const ambar = Color(0xFFF2B84B);
}

ThemeData buildTheme() {
  final scheme = ColorScheme.fromSeed(
    seedColor: AppColors.marquise,
    brightness: Brightness.dark,
    primary: AppColors.marquise,
    surface: AppColors.superficie,
  );
  return ThemeData(
    useMaterial3: true,
    colorScheme: scheme,
    scaffoldBackgroundColor: AppColors.carpete,
    appBarTheme: const AppBarTheme(
      backgroundColor: AppColors.superficie,
      foregroundColor: AppColors.ingresso,
      elevation: 0,
    ),
    inputDecorationTheme: InputDecorationTheme(
      filled: true,
      fillColor: AppColors.superficie,
      border: OutlineInputBorder(
        borderRadius: BorderRadius.circular(10),
        borderSide: const BorderSide(color: AppColors.borda, width: 2),
      ),
      enabledBorder: OutlineInputBorder(
        borderRadius: BorderRadius.circular(10),
        borderSide: const BorderSide(color: AppColors.borda, width: 2),
      ),
      focusedBorder: OutlineInputBorder(
        borderRadius: BorderRadius.circular(10),
        borderSide: const BorderSide(color: AppColors.marquise, width: 2),
      ),
    ),
    filledButtonTheme: FilledButtonThemeData(
      style: FilledButton.styleFrom(
        backgroundColor: AppColors.marquise,
        foregroundColor: Colors.white,
        minimumSize: const Size.fromHeight(50),
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(10)),
        textStyle: const TextStyle(fontWeight: FontWeight.w700, fontSize: 16),
      ),
    ),
  );
}
