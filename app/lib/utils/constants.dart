class AppConstants {
  static const String baseUrl = 'http://localhost:8000';
  static const String apiUrl = '$baseUrl/api';
  
  // API Endpoints
  static const String loginEndpoint = '$apiUrl/token/';
  static const String refreshTokenEndpoint = '$apiUrl/token/refresh/';
  static const String usersEndpoint = '$apiUrl/users/';
  static const String studentsEndpoint = '$apiUrl/students/';
  static const String teachersEndpoint = '$apiUrl/teachers/';
  static const String coursesEndpoint = '$apiUrl/courses/';
  
  // Storage Keys
  static const String accessTokenKey = 'access_token';
  static const String refreshTokenKey = 'refresh_token';
  static const String userKey = 'user';
  static const String rememberMeKey = 'remember_me';
  static const String savedUsernameKey = 'saved_username';
  static const String savedPasswordKey = 'saved_password';
  
  // App Colors
  static const int primaryColor = 0xFF1976D2;
  static const int secondaryColor = 0xFFFF9800;
  static const int backgroundColor = 0xFFF5F5F5;
  static const int textColor = 0xFF333333;
  static const int successColor = 0xFF4CAF50;
  static const int errorColor = 0xFFF44336;
  static const int warningColor = 0xFFFF9800;
}
