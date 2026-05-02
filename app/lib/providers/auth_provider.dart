import 'dart:convert';
import 'package:flutter/foundation.dart';
import 'package:shared_preferences/shared_preferences.dart';
import '../models/user.dart';
import '../services/api_service.dart';
import '../utils/constants.dart';

class AuthProvider with ChangeNotifier {
  final ApiService _apiService;
  User? _user;
  bool _isLoading = false;
  String? _errorMessage;
  bool _rememberMe = false;
  String _savedUsername = '';
  String _savedPassword = '';

  AuthProvider({ApiService? apiService}) : _apiService = apiService ?? ApiService();

  User? get user => _user;
  bool get isLoading => _isLoading;
  String? get errorMessage => _errorMessage;
  bool get isAuthenticated => _user != null;
  bool get rememberMe => _rememberMe;
  String get savedUsername => _savedUsername;
  String get savedPassword => _savedPassword;

  Future<void> login(String username, String password, {bool remember = false}) async {
    _isLoading = true;
    _errorMessage = null;
    notifyListeners();

    try {
      await _apiService.login(username, password);
      await _loadUser();

      // 如果选择记住密码，保存用户名和密码
      if (remember) {
        await _saveCredentials(username, password);
      } else {
        await _clearCredentials();
      }
    } catch (e) {
      _errorMessage = e.toString();
    } finally {
      _isLoading = false;
      notifyListeners();
    }
  }

  Future<void> _saveCredentials(String username, String password) async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.setBool(AppConstants.rememberMeKey, true);
    await prefs.setString(AppConstants.savedUsernameKey, username);
    await prefs.setString(AppConstants.savedPasswordKey, password);
    _rememberMe = true;
    _savedUsername = username;
    _savedPassword = password;
  }

  Future<void> _clearCredentials() async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.remove(AppConstants.rememberMeKey);
    await prefs.remove(AppConstants.savedUsernameKey);
    await prefs.remove(AppConstants.savedPasswordKey);
    _rememberMe = false;
    _savedUsername = '';
    _savedPassword = '';
  }

  Future<void> loadSavedCredentials() async {
    final prefs = await SharedPreferences.getInstance();
    _rememberMe = prefs.getBool(AppConstants.rememberMeKey) ?? false;
    if (_rememberMe) {
      _savedUsername = prefs.getString(AppConstants.savedUsernameKey) ?? '';
      _savedPassword = prefs.getString(AppConstants.savedPasswordKey) ?? '';
    }
    notifyListeners();
  }

  Future<void> _loadUser() async {
    _user = await _apiService.getCurrentUser();
    if (_user != null) {
      final prefs = await SharedPreferences.getInstance();
      await prefs.setString(AppConstants.userKey, jsonEncode(_user!.toJson()));
    }
  }

  Future<void> checkAuthStatus() async {
    final prefs = await SharedPreferences.getInstance();
    final userJson = prefs.getString(AppConstants.userKey);
    if (userJson != null) {
      try {
        _user = User.fromJson(jsonDecode(userJson));
      } catch (e) {
        await logout();
      }
    }
    await loadSavedCredentials();
    notifyListeners();
  }

  Future<void> logout() async {
    await _apiService.logout();
    _user = null;
    await _clearCredentials();
    notifyListeners();
  }

  void clearError() {
    _errorMessage = null;
    notifyListeners();
  }
}
