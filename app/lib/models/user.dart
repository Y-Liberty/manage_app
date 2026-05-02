class User {
  final int id;
  final String username;
  final String? email;
  final String role;
  final String? realName;
  final String? phone;
  final bool isActive;
  final DateTime createdAt;

  User({
    required this.id,
    required this.username,
    this.email,
    required this.role,
    this.realName,
    this.phone,
    required this.isActive,
    required this.createdAt,
  });

  factory User.fromJson(Map<String, dynamic> json) {
    return User(
      id: json['id'],
      username: json['username'],
      email: json['email'],
      role: json['role'],
      realName: json['real_name'],
      phone: json['phone'],
      isActive: json['is_active'],
      createdAt: DateTime.parse(json['created_at']),
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'id': id,
      'username': username,
      'email': email,
      'role': role,
      'real_name': realName,
      'phone': phone,
      'is_active': isActive,
      'created_at': createdAt.toIso8601String(),
    };
  }
}
