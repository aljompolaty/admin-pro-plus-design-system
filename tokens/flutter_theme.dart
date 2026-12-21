// Admin Pro Plus — Flutter theme v1.0.0 (generated)
// pubspec.yaml → fonts: family HacenSaudiArabia: HacenSaudiArabia.ttf (400) + HacenSaudiArabia-XL.ttf (weight: 800)
import 'package:flutter/material.dart';

class AppColors {
  static const blue50 = Color(0xFFEFF8FF);
  static const blue100 = Color(0xFFDCF0FF);
  static const blue200 = Color(0xFFB8E1FE);
  static const blue300 = Color(0xFF86CDFD);
  static const blue400 = Color(0xFF5AB6F1);
  static const blue500 = Color(0xFF2294D2);
  static const blue600 = Color(0xFF0175AB);
  static const blue700 = Color(0xFF015D89);
  static const blue800 = Color(0xFF034668);
  static const blue900 = Color(0xFF023049);
  static const blue950 = Color(0xFF001E31);
  static const orange50 = Color(0xFFFEF5EE);
  static const orange100 = Color(0xFFFFE8D8);
  static const orange200 = Color(0xFFFFD0AE);
  static const orange300 = Color(0xFFFEB074);
  static const orange400 = Color(0xFFF3913A);
  static const orange500 = Color(0xFFF4891F);
  static const orange600 = Color(0xFFA25705);
  static const orange700 = Color(0xFF824403);
  static const orange800 = Color(0xFF633302);
  static const orange900 = Color(0xFF462200);
  static const orange950 = Color(0xFF2D1401);
  static const green50 = Color(0xFFEFFBED);
  static const green100 = Color(0xFFDDF5D9);
  static const green200 = Color(0xFFBEE9B7);
  static const green300 = Color(0xFF98D88F);
  static const green400 = Color(0xFF73C369);
  static const green500 = Color(0xFF52AA47);
  static const green600 = Color(0xFF2E8223);
  static const green700 = Color(0xFF1D6812);
  static const green800 = Color(0xFF0C5003);
  static const green900 = Color(0xFF053701);
  static const green950 = Color(0xFF022400);
  static const red50 = Color(0xFFFFF4F3);
  static const red100 = Color(0xFFFEE7E5);
  static const red200 = Color(0xFFFFCDCA);
  static const red300 = Color(0xFFFEAAA7);
  static const red400 = Color(0xFFFE817F);
  static const red500 = Color(0xFFEB253D);
  static const red600 = Color(0xFFCD012C);
  static const red700 = Color(0xFFA40122);
  static const red800 = Color(0xFF7E0118);
  static const red900 = Color(0xFF5A000D);
  static const red950 = Color(0xFF3C0006);
  static const navy50 = Color(0xFFF2F7FE);
  static const navy100 = Color(0xFFDEEDFE);
  static const navy200 = Color(0xFFBAD7F9);
  static const navy300 = Color(0xFF94B8E0);
  static const navy400 = Color(0xFF668FBE);
  static const navy500 = Color(0xFF3F6B9D);
  static const navy600 = Color(0xFF255281);
  static const navy700 = Color(0xFF103E6C);
  static const navy800 = Color(0xFF00305D);
  static const navy900 = Color(0xFF0B2A4A);
  static const navy950 = Color(0xFF001630);
  static const neutral50 = Color(0xFFF8FAFC);
  static const neutral100 = Color(0xFFF0F4F6);
  static const neutral200 = Color(0xFFE2E7EB);
  static const neutral300 = Color(0xFFCED5DB);
  static const neutral400 = Color(0xFF9CA6AD);
  static const neutral500 = Color(0xFF717C84);
  static const neutral600 = Color(0xFF545F68);
  static const neutral700 = Color(0xFF3D4A52);
  static const neutral800 = Color(0xFF25323B);
  static const neutral900 = Color(0xFF111F28);
  static const neutral950 = Color(0xFF051018);
}

const _textTheme = TextTheme(
    displayLarge: TextStyle(fontFamily: 'HacenSaudiArabia', fontSize: 56, height: 1.25, fontWeight: FontWeight.w800),
    displayMedium: TextStyle(fontFamily: 'HacenSaudiArabia', fontSize: 44, height: 1.3, fontWeight: FontWeight.w800),
    headlineLarge: TextStyle(fontFamily: 'HacenSaudiArabia', fontSize: 36, height: 1.35, fontWeight: FontWeight.w800),
    headlineMedium: TextStyle(fontFamily: 'HacenSaudiArabia', fontSize: 28, height: 1.4, fontWeight: FontWeight.w800),
    titleLarge: TextStyle(fontFamily: 'HacenSaudiArabia', fontSize: 22, height: 1.45, fontWeight: FontWeight.w800),
    titleMedium: TextStyle(fontFamily: 'HacenSaudiArabia', fontSize: 18, height: 1.5, fontWeight: FontWeight.w800),
    bodyLarge: TextStyle(fontFamily: 'HacenSaudiArabia', fontSize: 18, height: 1.8, fontWeight: FontWeight.w400),
    bodyMedium: TextStyle(fontFamily: 'HacenSaudiArabia', fontSize: 16, height: 1.75, fontWeight: FontWeight.w400),
    bodySmall: TextStyle(fontFamily: 'HacenSaudiArabia', fontSize: 14, height: 1.7, fontWeight: FontWeight.w400),
    labelLarge: TextStyle(fontFamily: 'HacenSaudiArabia', fontSize: 14, height: 1.4, fontWeight: FontWeight.w800),
    labelSmall: TextStyle(fontFamily: 'HacenSaudiArabia', fontSize: 12, height: 1.6, fontWeight: FontWeight.w400),
);

final ThemeData appLightTheme = ThemeData(
  useMaterial3: true,
  fontFamily: 'HacenSaudiArabia',
  colorScheme: ColorScheme(
    brightness: Brightness.light,
    primary: Color(0xFF0175AB),
    onPrimary: Color(0xFFFFFFFF),
    secondary: Color(0xFF0B2A4A),
    onSecondary: Color(0xFFFFFFFF),
    tertiary: Color(0xFFF4891F),
    error: Color(0xFFCD012C),
    onError: Color(0xFFFFFFFF),
    surface: Color(0xFFFFFFFF),
    onSurface: Color(0xFF111F28),
    onSurfaceVariant: Color(0xFF3D4A52),
    outline: Color(0xFFCED5DB),
    outlineVariant: Color(0xFFE2E7EB),
  ),
  scaffoldBackgroundColor: Color(0xFFF8FAFC),
  textTheme: _textTheme,
);

final ThemeData appDarkTheme = ThemeData(
  useMaterial3: true,
  fontFamily: 'HacenSaudiArabia',
  colorScheme: ColorScheme(
    brightness: Brightness.dark,
    primary: Color(0xFF5AB6F1),
    onPrimary: Color(0xFF001630),
    secondary: Color(0xFFF8FAFC),
    onSecondary: Color(0xFF001630),
    tertiary: Color(0xFFF3913A),
    error: Color(0xFFFE817F),
    onError: Color(0xFFFFFFFF),
    surface: Color(0xFF0B2A4A),
    onSurface: Color(0xFFF8FAFC),
    onSurfaceVariant: Color(0xFFBAD7F9),
    outline: Color(0xFF103E6C),
    outlineVariant: Color(0xFF00305D),
  ),
  scaffoldBackgroundColor: Color(0xFF001630),
  textTheme: _textTheme,
);
