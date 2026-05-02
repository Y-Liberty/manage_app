# 少儿编程机构管理系统

这是一个完整的少儿编程机构管理系统，包含Flutter移动应用和Django后端API。

## 项目结构

```
Manage_APP/
├── app/                    # Flutter移动应用
├── backend/                # Django后端服务
├── database/               # 数据库脚本
├── documents/              # 项目文档
└── prototype/              # UI原型
```

## 技术栈

### 前端
- Flutter 3.x
- Provider (状态管理)
- HTTP (网络请求)
- SharedPreferences (本地存储)

### 后端
- Django 4.x+
- Django REST Framework
- Simple JWT (认证)
- SQLite (开发数据库)

## 快速开始

### 后端设置

1. 进入后端目录：
```bash
cd backend
```

2. 安装Python依赖：
```bash
pip install -r requirements.txt
```

3. 运行数据库迁移：
```bash
python manage.py migrate
```

4. 创建超级用户（如果还没有的话）：
```bash
python manage.py createsuperuser
```

5. 启动Django开发服务器：
```bash
python manage.py runserver
```

后端服务将在 `http://localhost:8000` 启动。

### 前端设置

1. 进入app目录：
```bash
cd app
```

2. 安装Flutter依赖：
```bash
flutter pub get
```

3. 运行Flutter应用：
```bash
flutter run
```

## 默认账号

- 用户名：`admin`
- 密码：`admin123`

## 功能模块

- 用户认证与权限管理
- 学生与教师管理
- 课程管理
- 课程签到
- 作业管理
- 财务管理
- 积分商城
- 家校互动

## API文档

### 认证接口

- `POST /api/token/` - 用户登录，获取Token
- `POST /api/token/refresh/` - 刷新Token

### 基础接口

- `GET /api/users/me/` - 获取当前用户信息
- `GET /api/students/` - 学生列表
- `GET /api/teachers/` - 教师列表
- `GET /api/courses/` - 课程列表

## 开发说明

### 后端开发

主要应用：
- `accounts` - 用户账号管理
- `students` - 学生与教师管理
- `courses` - 课程与作业管理
- `finance` - 财务管理
- `mall` - 积分商城
- `api` - API接口

### 前端开发

主要文件结构：
- `lib/main.dart` - 应用入口
- `lib/screens/` - 屏幕页面
- `lib/providers/` - 状态管理
- `lib/models/` - 数据模型
- `lib/services/` - API服务
- `lib/utils/` - 工具类

## 注意事项

1. 本项目目前处于开发阶段，仅用于学习和演示
2. 生产环境请使用PostgreSQL等更强大的数据库
3. 请妥善保管SECRET_KEY等敏感信息
4. 建议使用HTTPS协议进行数据传输

## 下一步开发

- 完善所有API接口
- 实现所有前端页面
- 添加数据看板与报表功能
- 实现家长端功能
- 添加测试代码
- 性能优化
