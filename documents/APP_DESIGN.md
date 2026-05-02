# 少儿编程机构管理系统 - APP 设计文档

## 一、系统概述

本系统是为少儿编程机构打造的综合管理平台，旨在实现机构运营全流程数字化管理，涵盖账号管理、教学管理、财务管理、积分商城等核心功能模块。

## 二、角色与权限设计

| 角色 | 功能权限 |
| :--- | :--- |
| **管理员** | 账号管理、教师管理、学生管理、课程管理、财务管理、积分商城管理、数据看板、自定义报表、参数配置、日志管理、数据备份、活动管理 |
| **财务** | 财务管理、数据看板、自定义报表 |
| **教师** | 学生管理、积分商城管理、课程签到、作业管理 |
| **学生** | 查询课时、查询积分、积分商城兑换、作业查看与提交 |
| **家长** | 查看孩子学习进度、查看课时消耗、在线缴费、接收学习周报/月报 |

## 三、前端页面设计

### 3.1 通用页面

| 页面名称 | 路径 | 功能描述 | 访问角色 |
| :--- | :--- | :--- | :--- |
| 登录页 | `/login` | 用户登录、密码找回 | 所有角色 |
| 首页/仪表盘 | `/dashboard` | 角色专属首页，展示关键数据概览 | 所有角色 |
| 个人中心 | `/profile` | 修改个人信息、密码设置 | 所有角色 |
| 消息中心 | `/messages` | 系统消息、通知公告、私信 | 所有角色 |

### 3.2 管理员页面

| 页面名称 | 路径 | 功能描述 |
| :--- | :--- | :--- |
| 账号管理列表 | `/admin/accounts` | 查看所有账号、新增账号、编辑账号、删除账号、权限设置 |
| 账号详情 | `/admin/accounts/:id` | 查看单个账号详细信息 |
| 教师管理列表 | `/admin/teachers` | 教师信息管理、课程分配、考勤统计 |
| 教师详情 | `/admin/teachers/:id` | 查看教师详情、授课记录 |
| 学生管理列表 | `/admin/students` | 学生信息管理、班级分配、课时管理 |
| 学生详情 | `/admin/students/:id` | 查看学生详情、学习进度、课时记录 |
| 课程管理列表 | `/admin/courses` | 课程创建、编辑、删除、状态管理 |
| 课程详情 | `/admin/courses/:id` | 课程详情、选课学生管理 |
| 财务管理列表 | `/admin/finance` | 收支记录、统计报表、账单管理 |
| 积分商城管理 | `/admin/mall` | 商品管理、兑换记录、积分规则设置 |
| **数据看板** | `/admin/dashboard` | 运营数据可视化、实时数据展示 |
| **自定义报表** | `/admin/reports` | 报表模板管理、自定义条件查询、数据导出 |
| **参数配置** | `/admin/settings` | 积分规则设置、课时计算规则、系统开关配置 |
| **日志管理** | `/admin/logs` | 操作日志查询、日志导出、异常操作告警 |
| **活动管理** | `/admin/activities` | 活动创建、报名管理、活动签到与核销 |

### 3.3 财务页面

| 页面名称 | 路径 | 功能描述 |
| :--- | :--- | :--- |
| 财务首页 | `/finance/dashboard` | 财务数据概览、统计图表 |
| 收支记录 | `/finance/records` | 收入/支出记录查询、筛选、导出 |
| 账单管理 | `/finance/bills` | 账单生成、发送、核销 |
| 统计报表 | `/finance/reports` | 月度/季度/年度财务报表 |
| **数据看板** | `/finance/dashboard` | 财务数据可视化分析 |
| **自定义报表** | `/finance/custom-reports` | 自定义财务报表生成与导出 |

### 3.4 教师页面

| 页面名称 | 路径 | 功能描述 |
| :--- | :--- | :--- |
| 教师首页 | `/teacher/dashboard` | 授课安排、学生概况 |
| 我的学生 | `/teacher/students` | 管理所教学生、查看学习进度 |
| 学生详情 | `/teacher/students/:id` | 学生详细信息、课时记录 |
| 积分管理 | `/teacher/points` | 积分发放、积分记录查询 |
| **课程签到** | `/teacher/attendance` | 课堂签到、出勤统计、缺勤提醒 |
| **作业管理** | `/teacher/homework` | 作业布置、作业批改、作业统计 |

### 3.5 学生页面

| 页面名称 | 路径 | 功能描述 |
| :--- | :--- | :--- |
| 学生首页 | `/student/dashboard` | 剩余课时、当前积分展示 |
| 课时查询 | `/student/courses` | 已购课程、剩余课时、上课记录 |
| 积分查询 | `/student/points` | 积分余额、积分明细 |
| 积分商城 | `/student/mall` | 商品浏览、积分兑换 |
| 兑换记录 | `/student/orders` | 兑换订单查询、订单状态 |
| **作业中心** | `/student/homework` | 作业列表、作业提交、作业查看 |

### 3.6 家长页面

| 页面名称 | 路径 | 功能描述 |
| :--- | :--- | :--- |
| 家长首页 | `/parent/dashboard` | 孩子学习概况、课时消耗、积分情况 |
| 学习进度 | `/parent/progress` | 查看孩子学习进度、课程记录 |
| 课时管理 | `/parent/hours` | 课时消耗记录、剩余课时提醒 |
| 在线缴费 | `/parent/payment` | 课程购买、课时充值、账单支付 |
| 学习报告 | `/parent/reports` | 周报/月报查看、学习分析 |

## 四、后端功能模块设计

### 4.1 用户认证模块

| API 路径 | 方法 | 功能描述 |
| :--- | :--- | :--- |
| `/api/auth/login/` | POST | 用户登录 |
| `/api/auth/logout/` | POST | 用户登出 |
| `/api/auth/register/` | POST | 用户注册（管理员） |
| `/api/auth/password/reset/` | POST | 密码重置 |
| `/api/auth/user/` | GET | 获取当前用户信息 |

### 4.2 账号管理模块

| API 路径 | 方法 | 功能描述 |
| :--- | :--- | :--- |
| `/api/accounts/` | GET/POST | 获取账号列表/创建账号 |
| `/api/accounts/:id/` | GET/PUT/DELETE | 获取/更新/删除账号 |
| `/api/accounts/:id/permissions/` | PUT | 更新账号权限 |

### 4.3 教师管理模块

| API 路径 | 方法 | 功能描述 |
| :--- | :--- | :--- |
| `/api/teachers/` | GET/POST | 获取教师列表/创建教师 |
| `/api/teachers/:id/` | GET/PUT/DELETE | 获取/更新/删除教师 |
| `/api/teachers/:id/courses/` | GET | 获取教师授课列表 |

### 4.4 学生管理模块

| API 路径 | 方法 | 功能描述 |
| :--- | :--- | :--- |
| `/api/students/` | GET/POST | 获取学生列表/创建学生 |
| `/api/students/:id/` | GET/PUT/DELETE | 获取/更新/删除学生 |
| `/api/students/:id/courses/` | GET | 获取学生选课列表 |
| `/api/students/:id/points/` | GET | 获取学生积分记录 |

### 4.5 课程管理模块

| API 路径 | 方法 | 功能描述 |
| :--- | :--- | :--- |
| `/api/courses/` | GET/POST | 获取课程列表/创建课程 |
| `/api/courses/:id/` | GET/PUT/DELETE | 获取/更新/删除课程 |
| `/api/courses/:id/students/` | GET/POST | 获取/添加选课学生 |

### 4.6 财务管理模块

| API 路径 | 方法 | 功能描述 |
| :--- | :--- | :--- |
| `/api/finance/records/` | GET/POST | 获取收支记录/创建记录 |
| `/api/finance/records/:id/` | GET/PUT/DELETE | 获取/更新/删除记录 |
| `/api/finance/bills/` | GET/POST | 获取账单列表/生成账单 |
| `/api/finance/reports/` | GET | 生成财务报表 |

### 4.7 积分商城模块

| API 路径 | 方法 | 功能描述 |
| :--- | :--- | :--- |
| `/api/mall/products/` | GET | 获取商品列表 |
| `/api/mall/products/:id/` | GET | 获取商品详情 |
| `/api/mall/orders/` | GET/POST | 获取订单列表/创建订单 |
| `/api/mall/orders/:id/` | GET/PUT | 获取/更新订单状态 |
| `/api/mall/points/` | POST | 积分发放/扣除 |

### 4.8 课程签到模块

| API 路径 | 方法 | 功能描述 |
| :--- | :--- | :--- |
| `/api/attendance/` | GET/POST | 获取签到记录/创建签到 |
| `/api/attendance/:id/` | GET/PUT | 获取/更新签到记录 |
| `/api/attendance/course/:course_id/` | GET | 获取课程签到列表 |
| `/api/attendance/student/:student_id/` | GET | 获取学生出勤记录 |

### 4.9 作业管理模块

| API 路径 | 方法 | 功能描述 |
| :--- | :--- | :--- |
| `/api/homework/` | GET/POST | 获取作业列表/创建作业 |
| `/api/homework/:id/` | GET/PUT/DELETE | 获取/更新/删除作业 |
| `/api/homework/:id/submit/` | POST | 提交作业 |
| `/api/homework/:id/grade/` | PUT | 批改作业 |
| `/api/homework/student/:student_id/` | GET | 获取学生作业列表 |

### 4.10 活动管理模块

| API 路径 | 方法 | 功能描述 |
| :--- | :--- | :--- |
| `/api/activities/` | GET/POST | 获取活动列表/创建活动 |
| `/api/activities/:id/` | GET/PUT/DELETE | 获取/更新/删除活动 |
| `/api/activities/:id/register/` | POST | 活动报名 |
| `/api/activities/:id/attendance/` | POST | 活动签到 |

### 4.11 报表模块

| API 路径 | 方法 | 功能描述 |
| :--- | :--- | :--- |
| `/api/reports/dashboard/` | GET | 获取仪表盘数据 |
| `/api/reports/custom/` | POST | 自定义报表查询 |
| `/api/reports/export/` | POST | 导出报表（Excel/PDF） |

### 4.12 系统设置模块

| API 路径 | 方法 | 功能描述 |
| :--- | :--- | :--- |
| `/api/settings/` | GET/PUT | 获取/更新系统参数 |
| `/api/logs/` | GET | 查询操作日志 |
| `/api/logs/export/` | POST | 导出日志 |
| `/api/backup/` | POST | 创建数据备份 |
| `/api/backup/list/` | GET | 获取备份列表 |
| `/api/backup/restore/` | POST | 恢复数据 |

## 五、数据库设计

### 5.1 用户表 (users)

| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| id | Integer | Primary Key | 用户ID |
| username | CharField | Unique, Max Length 150 | 用户名 |
| password | CharField | Max Length 128 | 密码（加密存储） |
| email | EmailField | Unique | 邮箱 |
| role | CharField | Max Length 20 | 角色：admin/finance/teacher/student/parent |
| real_name | CharField | Max Length 50 | 真实姓名 |
| phone | CharField | Max Length 20 | 联系电话 |
| is_active | BooleanField | Default True | 是否启用 |
| created_at | DateTimeField | Auto Now Add | 创建时间 |
| updated_at | DateTimeField | Auto Now | 更新时间 |

### 5.2 教师表 (teachers)

| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| id | Integer | Primary Key | 教师ID |
| user_id | ForeignKey | Users, On Delete CASCADE | 关联用户 |
| subject | CharField | Max Length 50 | 授课科目 |
| experience | Integer | Default 0 | 教学经验（年） |
| avatar | CharField | Max Length 200 | 头像URL |

### 5.3 学生表 (students)

| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| id | Integer | Primary Key | 学生ID |
| user_id | ForeignKey | Users, On Delete CASCADE | 关联用户 |
| grade | CharField | Max Length 20 | 年级 |
| parent_phone | CharField | Max Length 20 | 家长电话 |
| total_hours | Integer | Default 0 | 总课时 |
| remaining_hours | Integer | Default 0 | 剩余课时 |
| points | Integer | Default 0 | 当前积分 |
| parent_id | ForeignKey | Users, On Delete SET NULL | 关联家长账号 |

### 5.4 课程表 (courses)

| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| id | Integer | Primary Key | 课程ID |
| name | CharField | Max Length 100 | 课程名称 |
| description | TextField | - | 课程描述 |
| subject | CharField | Max Length 50 | 科目 |
| duration | Integer | - | 课时长度（分钟） |
| price | DecimalField | Max Digits 10, Decimals 2 | 课程价格 |
| teacher_id | ForeignKey | Teachers, On Delete SET NULL | 授课教师 |
| status | CharField | Max Length 20 | 状态：active/inactive |

### 5.5 选课记录表 (course_enrollments)

| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| id | Integer | Primary Key | 选课记录ID |
| student_id | ForeignKey | Students, On Delete CASCADE | 学生ID |
| course_id | ForeignKey | Courses, On Delete CASCADE | 课程ID |
| enrolled_at | DateTimeField | Auto Now Add | 选课时间 |
| completed_hours | Integer | Default 0 | 已完成课时 |

### 5.6 财务记录表 (finance_records)

| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| id | Integer | Primary Key | 记录ID |
| type | CharField | Max Length 20 | 类型：income/expense |
| amount | DecimalField | Max Digits 12, Decimals 2 | 金额 |
| description | TextField | - | 描述 |
| student_id | ForeignKey | Students, On Delete SET NULL | 关联学生（可选） |
| created_at | DateTimeField | Auto Now Add | 创建时间 |

### 5.7 商品表 (products)

| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| id | Integer | Primary Key | 商品ID |
| name | CharField | Max Length 100 | 商品名称 |
| description | TextField | - | 商品描述 |
| points_required | Integer | - | 所需积分 |
| stock | Integer | Default 0 | 库存数量 |
| image | CharField | Max Length 200 | 商品图片URL |
| status | CharField | Max Length 20 | 状态：active/inactive |

### 5.8 兑换订单表 (orders)

| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| id | Integer | Primary Key | 订单ID |
| student_id | ForeignKey | Students, On Delete CASCADE | 学生ID |
| product_id | ForeignKey | Products, On Delete CASCADE | 商品ID |
| status | CharField | Max Length 20 | 状态：pending/shipped/completed/canceled |
| created_at | DateTimeField | Auto Now Add | 创建时间 |
| shipped_at | DateTimeField | Null | 发货时间 |

### 5.9 积分记录表 (point_records)

| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| id | Integer | Primary Key | 记录ID |
| student_id | ForeignKey | Students, On Delete CASCADE | 学生ID |
| change | Integer | - | 积分变化（正数增加，负数减少） |
| reason | CharField | Max Length 200 | 变动原因 |
| created_at | DateTimeField | Auto Now Add | 创建时间 |

### 5.10 签到记录表 (attendance)

| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| id | Integer | Primary Key | 签到记录ID |
| course_id | ForeignKey | Courses, On Delete CASCADE | 课程ID |
| student_id | ForeignKey | Students, On Delete CASCADE | 学生ID |
| status | CharField | Max Length 20 | 状态：present/absent/late |
| sign_in_time | DateTimeField | - | 签到时间 |
| created_at | DateTimeField | Auto Now Add | 创建时间 |

### 5.11 作业表 (homework)

| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| id | Integer | Primary Key | 作业ID |
| course_id | ForeignKey | Courses, On Delete CASCADE | 关联课程 |
| title | CharField | Max Length 100 | 作业标题 |
| content | TextField | - | 作业内容 |
| deadline | DateTimeField | - | 截止时间 |
| created_at | DateTimeField | Auto Now Add | 创建时间 |

### 5.12 作业提交表 (homework_submissions)

| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| id | Integer | Primary Key | 提交记录ID |
| homework_id | ForeignKey | Homework, On Delete CASCADE | 关联作业 |
| student_id | ForeignKey | Students, On Delete CASCADE | 学生ID |
| content | TextField | - | 提交内容 |
| score | Integer | Null | 评分 |
| comment | TextField | Null | 评语 |
| submitted_at | DateTimeField | Auto Now Add | 提交时间 |
| graded_at | DateTimeField | Null | 批改时间 |

### 5.13 活动表 (activities)

| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| id | Integer | Primary Key | 活动ID |
| name | CharField | Max Length 100 | 活动名称 |
| description | TextField | - | 活动描述 |
| start_time | DateTimeField | - | 开始时间 |
| end_time | DateTimeField | - | 结束时间 |
| max_participants | Integer | - | 最大参与人数 |
| status | CharField | Max Length 20 | 状态：draft/active/ended |
| created_at | DateTimeField | Auto Now Add | 创建时间 |

### 5.14 活动报名表 (activity_registrations)

| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| id | Integer | Primary Key | 报名记录ID |
| activity_id | ForeignKey | Activities, On Delete CASCADE | 关联活动 |
| student_id | ForeignKey | Students, On Delete CASCADE | 学生ID |
| status | CharField | Max Length 20 | 状态：registered/attended/canceled |
| registered_at | DateTimeField | Auto Now Add | 报名时间 |
| attended_at | DateTimeField | Null | 签到时间 |

### 5.15 系统参数表 (system_settings)

| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| id | Integer | Primary Key | 参数ID |
| key | CharField | Unique, Max Length 100 | 参数键 |
| value | TextField | - | 参数值 |
| description | CharField | Max Length 200 | 参数描述 |
| created_at | DateTimeField | Auto Now Add | 创建时间 |
| updated_at | DateTimeField | Auto Now | 更新时间 |

### 5.16 操作日志表 (operation_logs)

| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| id | Integer | Primary Key | 日志ID |
| user_id | ForeignKey | Users, On Delete SET NULL | 操作用户 |
| action | CharField | Max Length 100 | 操作类型 |
| module | CharField | Max Length 50 | 操作模块 |
| description | TextField | - | 操作描述 |
| ip_address | CharField | Max Length 50 | IP地址 |
| created_at | DateTimeField | Auto Now Add | 操作时间 |

### 5.17 数据备份表 (backups)

| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| id | Integer | Primary Key | 备份ID |
| filename | CharField | Max Length 200 | 备份文件名 |
| size | Integer | - | 文件大小（字节） |
| status | CharField | Max Length 20 | 状态：success/failed |
| created_at | DateTimeField | Auto Now Add | 创建时间 |

## 六、状态管理设计（Provider）

### 6.1 用户状态 (UserProvider)
- 当前用户信息
- 用户角色
- 登录状态

### 6.2 学生状态 (StudentProvider)
- 学生列表
- 当前学生详情
- 课时信息
- 积分信息

### 6.3 课程状态 (CourseProvider)
- 课程列表
- 当前课程详情
- 选课状态

### 6.4 积分商城状态 (MallProvider)
- 商品列表
- 订单列表
- 当前订单状态

### 6.5 财务状态 (FinanceProvider)
- 收支记录
- 统计数据

### 6.6 签到状态 (AttendanceProvider)
- 签到记录
- 出勤统计

### 6.7 作业状态 (HomeworkProvider)
- 作业列表
- 提交状态
- 批改结果

### 6.8 活动状态 (ActivityProvider)
- 活动列表
- 报名状态
- 签到记录

### 6.9 报表状态 (ReportProvider)
- 仪表盘数据
- 自定义报表数据

### 6.10 系统设置状态 (SettingsProvider)
- 系统参数
- 操作日志

## 七、界面设计要点

### 7.1 设计风格
- 采用 Material Design 设计规范
- 主色调：科技蓝 (#1976D2)
- 辅助色：活力橙 (#FF9800)
- 整体风格简洁、现代、友好

### 7.2 导航设计
- 底部导航栏（学生/家长端）：首页、课程、积分、商城、我的
- 侧边栏导航（管理端）：展开式菜单

### 7.3 响应式适配
- 支持手机、平板多尺寸适配
- 合理的字体大小和间距

## 八、安全设计

| 安全要点 | 实现方案 |
| :--- | :--- |
| 密码加密 | 使用 Django 内置密码哈希 |
| Token认证 | JWT Token 机制 |
| 权限控制 | 基于角色的访问控制 (RBAC) |
| 数据传输 | HTTPS 协议 |
| 输入校验 | 前后端双重校验 |
| 敏感信息 | 脱敏处理，日志脱敏 |

## 九、技术栈总结

### 前端
- **框架**: Flutter 3.x
- **语言**: Dart
- **UI组件**: Material Design
- **状态管理**: Provider
- **网络请求**: Dio / Http

### 后端
- **框架**: Django 4.x
- **语言**: Python 3.10+
- **数据库**: SQLite（开发）/ PostgreSQL（生产）
- **API**: Django REST Framework
- **认证**: JWT / TokenAuthentication

---

*文档版本: 2.0*  
*创建日期: 2026-04-30*
*更新内容: 新增课程签到、作业管理、家长端、活动管理、数据看板、自定义报表、参数配置、日志管理、数据备份功能*