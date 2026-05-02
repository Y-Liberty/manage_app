# 教育管理系统数据库设计方案

## 一、设计概述

### 1.1 业务需求分析
根据教育培训机构的业务特点，系统需要管理以下核心数据：
- **用户管理**: 管理员、财务人员、教师、学生、家长
- **课程管理**: 课程分类、课程信息、班级管理
- **教学管理**: 报名记录、考勤记录、课时管理、作业管理
- **财务管理**: 收费记录、支出记录、账户管理
- **积分系统**: 积分记录、积分商品、积分兑换
- **活动管理**: 活动信息、活动报名、活动签到
- **系统设置**: 参数配置、操作日志、数据备份

### 1.2 设计原则
1. **遵循第三范式**: 减少数据冗余，保证数据一致性
2. **灵活扩展性**: 支持业务未来扩展
3. **清晰的外键关系**: 建立合理的数据关联
4. **适当的索引**: 优化查询性能

---

## 二、数据库表结构设计

### 2.1 用户认证层

#### 表: `users`（用户账号表）

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | 用户ID |
| `username` | VARCHAR(50) | UNIQUE, NOT NULL | 登录账号 |
| `password_hash` | VARCHAR(255) | NOT NULL | 密码哈希 |
| `email` | VARCHAR(100) | UNIQUE | 邮箱 |
| `role` | ENUM | NOT NULL | 用户角色：super_admin, admin, finance, teacher, student, parent |
| `status` | TINYINT(1) | DEFAULT 1 | 状态：1-启用, 0-禁用 |
| `last_login` | TIMESTAMP | NULL | 最后登录时间 |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| `updated_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP | 更新时间 |

**索引**: `idx_users_username`, `idx_users_role`, `idx_users_status`

---

### 2.2 用户信息层

#### 表: `admin_profiles`（管理员信息表）

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | 记录ID |
| `user_id` | INT | FOREIGN KEY → users.id, UNIQUE | 关联用户ID |
| `nickname` | VARCHAR(50) | NULL | 昵称 |
| `real_name` | VARCHAR(50) | NOT NULL | 真实姓名 |
| `phone` | VARCHAR(20) | NULL | 联系电话 |
| `wechat` | VARCHAR(50) | NULL | 微信号 |
| `gender` | TINYINT | NULL | 性别：0-女, 1-男 |
| `birth_date` | DATE | NULL | 出生日期 |
| `avatar_url` | VARCHAR(255) | NULL | 头像URL |
| `remark` | TEXT | NULL | 备注 |

#### 表: `finance_profiles`（财务人员信息表）

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | 记录ID |
| `user_id` | INT | FOREIGN KEY → users.id, UNIQUE | 关联用户ID |
| `nickname` | VARCHAR(50) | NULL | 昵称 |
| `real_name` | VARCHAR(50) | NOT NULL | 真实姓名 |
| `phone` | VARCHAR(20) | NULL | 联系电话 |
| `wechat` | VARCHAR(50) | NULL | 微信号 |
| `gender` | TINYINT | NULL | 性别：0-女, 1-男 |
| `birth_date` | DATE | NULL | 出生日期 |
| `avatar_url` | VARCHAR(255) | NULL | 头像URL |
| `remark` | TEXT | NULL | 备注 |

#### 表: `teachers`（教师信息表）

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | 教师ID |
| `user_id` | INT | FOREIGN KEY → users.id, UNIQUE | 关联用户ID |
| `nickname` | VARCHAR(50) | NULL | 昵称 |
| `real_name` | VARCHAR(50) | NOT NULL | 真实姓名 |
| `phone` | VARCHAR(20) | NULL | 联系电话 |
| `wechat` | VARCHAR(50) | NULL | 微信号 |
| `gender` | TINYINT | NULL | 性别：0-女, 1-男 |
| `birth_date` | DATE | NULL | 出生日期 |
| `avatar_url` | VARCHAR(255) | NULL | 头像URL |
| `subjects` | VARCHAR(200) | NULL | 擅长科目，逗号分隔 |
| `experience` | TEXT | NULL | 教学经验 |
| `education` | VARCHAR(100) | NULL | 学历 |
| `title` | VARCHAR(50) | NULL | 职称 |
| `salary_type` | TINYINT | DEFAULT 1 | 薪资类型：1-课时费, 2-月薪 |
| `hourly_rate` | DECIMAL(10,2) | DEFAULT 0.00 | 课时费标准 |

**索引**: `idx_teachers_user_id`

#### 表: `students`（学生信息表）

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | 学生ID |
| `user_id` | INT | FOREIGN KEY → users.id, UNIQUE | 关联用户ID |
| `parent_id` | INT | FOREIGN KEY → parents.id, NULL | 关联家长ID |
| `real_name` | VARCHAR(50) | NOT NULL | 真实姓名 |
| `phone` | VARCHAR(20) | NULL | 联系电话 |
| `parent_phone` | VARCHAR(20) | NULL | 家长电话 |
| `gender` | TINYINT | NULL | 性别：0-女, 1-男 |
| `birth_date` | DATE | NULL | 出生日期 |
| `avatar_url` | VARCHAR(255) | NULL | 头像URL |
| `status` | TINYINT | DEFAULT 1 | 状态：1-在读, 2-请假, 3-已毕业 |
| `emergency_contact` | VARCHAR(50) | NULL | 紧急联系人 |
| `emergency_phone` | VARCHAR(20) | NULL | 紧急联系电话 |
| `address` | VARCHAR(200) | NULL | 住址 |
| `grade` | VARCHAR(20) | NULL | 年级 |
| `school` | VARCHAR(100) | NULL | 学校 |
| `total_hours` | INT | DEFAULT 0 | 总课时 |
| `remaining_hours` | INT | DEFAULT 0 | 剩余课时 |
| `points` | INT | DEFAULT 0 | 当前积分 |

**索引**: `idx_students_user_id`, `idx_students_status`, `idx_students_parent_phone`, `idx_students_parent_id`

#### 表: `parents`（家长信息表）

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | 家长ID |
| `user_id` | INT | FOREIGN KEY → users.id, UNIQUE | 关联用户ID |
| `nickname` | VARCHAR(50) | NULL | 昵称 |
| `real_name` | VARCHAR(50) | NOT NULL | 真实姓名 |
| `phone` | VARCHAR(20) | NULL | 联系电话 |
| `wechat` | VARCHAR(50) | NULL | 微信号 |
| `gender` | TINYINT | NULL | 性别：0-女, 1-男 |
| `avatar_url` | VARCHAR(255) | NULL | 头像URL |

**索引**: `idx_parents_user_id`

---

### 2.3 课程管理层

#### 表: `course_categories`（课程分类表）

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | 分类ID |
| `name` | VARCHAR(50) | NOT NULL, UNIQUE | 分类名称 |
| `code` | VARCHAR(20) | UNIQUE | 分类编码 |
| `description` | VARCHAR(200) | NULL | 分类描述 |
| `sort_order` | INT | DEFAULT 0 | 排序号 |
| `status` | TINYINT(1) | DEFAULT 1 | 状态：1-启用, 0-禁用 |

**索引**: `idx_course_categories_code`, `idx_course_categories_sort_order`

#### 表: `courses`（课程/班级表）

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | 课程ID |
| `name` | VARCHAR(100) | NOT NULL | 课程名称 |
| `category_id` | INT | FOREIGN KEY → course_categories.id | 分类ID |
| `teacher_id` | INT | FOREIGN KEY → teachers.id | 主讲教师ID |
| `course_type` | TINYINT | DEFAULT 1 | 类型：1-班课, 2-一对一 |
| `min_students` | INT | DEFAULT 3 | 最小开班人数 |
| `max_students` | INT | DEFAULT 15 | 最大人数 |
| `price_per_hour` | DECIMAL(10,2) | NOT NULL | 课时单价 |
| `total_hours` | INT | NOT NULL | 总课时数 |
| `classroom` | VARCHAR(100) | NULL | 教室/地点 |
| `schedule` | VARCHAR(200) | NULL | 上课时间描述 |
| `start_date` | DATE | NULL | 开课日期 |
| `end_date` | DATE | NULL | 结课日期 |
| `status` | TINYINT | DEFAULT 1 | 状态：1-招生中, 2-已满班, 3-已结课, 4-停开 |
| `description` | TEXT | NULL | 课程描述 |
| `cover_image` | VARCHAR(255) | NULL | 封面图URL |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| `updated_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP | 更新时间 |

**索引**: `idx_courses_category_id`, `idx_courses_teacher_id`, `idx_courses_status`

---

### 2.4 教学管理层

#### 表: `enrollments`（报名记录表）

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | 报名ID |
| `student_id` | INT | FOREIGN KEY → students.id | 学生ID |
| `course_id` | INT | FOREIGN KEY → courses.id | 课程ID |
| `enrolled_at` | DATE | NOT NULL | 报名日期 |
| `status` | TINYINT | DEFAULT 1 | 状态：1-在读, 2-暂停, 3-已完成 |
| `remaining_hours` | INT | DEFAULT 0 | 剩余课时 |
| `payment_status` | TINYINT | DEFAULT 0 | 缴费状态：0-未缴费, 1-部分缴费, 2-已全额缴费 |
| `total_paid` | DECIMAL(10,2) | DEFAULT 0.00 | 已缴金额 |
| `remark` | TEXT | NULL | 备注 |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| `updated_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP | 更新时间 |

**唯一约束**: `uk_enrollments_student_course (student_id, course_id)`
**索引**: `idx_enrollments_student_id`, `idx_enrollments_course_id`, `idx_enrollments_status`

#### 表: `attendances`（考勤记录表）

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | 考勤ID |
| `enrollment_id` | INT | FOREIGN KEY → enrollments.id | 报名记录ID |
| `class_date` | DATE | NOT NULL | 上课日期 |
| `start_time` | TIME | NULL | 开始时间 |
| `end_time` | TIME | NULL | 结束时间 |
| `hours_used` | INT | DEFAULT 1 | 消耗课时 |
| `is_present` | TINYINT | DEFAULT 1 | 出勤状态：1-到课, 2-请假, 3-缺勤 |
| `teacher_comment` | VARCHAR(255) | NULL | 教师点评 |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

**索引**: `idx_attendances_enrollment_id`, `idx_attendances_class_date`

#### 表: `hour_changes`（课时变动记录表）

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | 变动ID |
| `student_id` | INT | FOREIGN KEY → students.id | 学生ID |
| `enrollment_id` | INT | FOREIGN KEY → enrollments.id, NULL | 报名ID（可选） |
| `change_type` | TINYINT | NOT NULL | 变动类型：1-充值, 2-消耗, 3-赠送, 4-退款 |
| `hours` | INT | NOT NULL | 变动课时数 |
| `description` | VARCHAR(200) | NULL | 变动说明 |
| `operator_id` | INT | FOREIGN KEY → users.id | 操作人ID |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

**索引**: `idx_hour_changes_student_id`, `idx_hour_changes_enrollment_id`

#### 表: `homework`（作业表）

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | 作业ID |
| `course_id` | INT | FOREIGN KEY → courses.id | 关联课程 |
| `title` | VARCHAR(100) | NOT NULL | 作业标题 |
| `content` | TEXT | NULL | 作业内容 |
| `deadline` | DATETIME | NULL | 截止时间 |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| `updated_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP | 更新时间 |

**索引**: `idx_homework_course_id`

#### 表: `homework_submissions`（作业提交表）

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | 提交记录ID |
| `homework_id` | INT | FOREIGN KEY → homework.id | 关联作业 |
| `student_id` | INT | FOREIGN KEY → students.id | 学生ID |
| `content` | TEXT | NULL | 提交内容 |
| `score` | INT | NULL | 评分 |
| `comment` | TEXT | NULL | 评语 |
| `submitted_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 提交时间 |
| `graded_at` | TIMESTAMP | NULL | 批改时间 |

**唯一约束**: `uk_homework_submissions (homework_id, student_id)`
**索引**: `idx_homework_submissions_homework_id`, `idx_homework_submissions_student_id`

---

### 2.5 财务管理层

#### 表: `financial_records`（财务流水表）

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | 流水ID |
| `record_type` | TINYINT | NOT NULL | 类型：1-收入, 2-支出 |
| `category` | VARCHAR(50) | NOT NULL | 分类：学费、课时费、材料费、房租等 |
| `amount` | DECIMAL(10,2) | NOT NULL | 金额 |
| `student_id` | INT | FOREIGN KEY → students.id, NULL | 关联学生 |
| `teacher_id` | INT | FOREIGN KEY → teachers.id, NULL | 关联教师 |
| `enrollment_id` | INT | FOREIGN KEY → enrollments.id, NULL | 关联报名 |
| `payment_method` | VARCHAR(20) | NULL | 支付方式：现金、微信、支付宝等 |
| `transaction_no` | VARCHAR(100) | NULL | 交易单号 |
| `description` | VARCHAR(200) | NULL | 备注说明 |
| `operator_id` | INT | FOREIGN KEY → users.id | 操作人ID |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

**索引**: `idx_financial_records_record_type`, `idx_financial_records_student_id`, `idx_financial_records_created_at`

#### 表: `accounts`（账户表）

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | 账户ID |
| `name` | VARCHAR(50) | NOT NULL | 账户名称 |
| `account_type` | TINYINT | DEFAULT 1 | 类型：1-现金, 2-微信, 3-支付宝, 4-银行 |
| `balance` | DECIMAL(12,2) | DEFAULT 0.00 | 账户余额 |
| `account_no` | VARCHAR(50) | NULL | 账号/卡号 |
| `status` | TINYINT(1) | DEFAULT 1 | 状态：1-启用, 0-禁用 |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

**索引**: `idx_accounts_account_type`

#### 表: `bills`（账单表）

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | 账单ID |
| `student_id` | INT | FOREIGN KEY → students.id | 学生ID |
| `enrollment_id` | INT | FOREIGN KEY → enrollments.id, NULL | 关联报名 |
| `amount` | DECIMAL(10,2) | NOT NULL | 账单金额 |
| `status` | TINYINT | DEFAULT 1 | 状态：1-待支付, 2-已支付, 3-已核销 |
| `due_date` | DATE | NULL | 到期日期 |
| `paid_at` | TIMESTAMP | NULL | 支付时间 |
| `description` | VARCHAR(200) | NULL | 账单说明 |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| `updated_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP | 更新时间 |

**索引**: `idx_bills_student_id`, `idx_bills_status`

---

### 2.6 积分系统

#### 表: `point_records`（积分变动记录）

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | 记录ID |
| `student_id` | INT | FOREIGN KEY → students.id | 学生ID |
| `change_type` | TINYINT | NOT NULL | 变动类型：1-获得, 2-消费, 3-过期 |
| `points` | INT | NOT NULL | 积分变动数量 |
| `description` | VARCHAR(200) | NULL | 变动说明 |
| `operator_id` | INT | FOREIGN KEY → users.id, NULL | 操作人ID |
| `expire_date` | DATE | NULL | 过期日期 |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

**索引**: `idx_point_records_student_id`

#### 表: `points_products`（积分商品表）

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | 商品ID |
| `name` | VARCHAR(100) | NOT NULL | 商品名称 |
| `description` | VARCHAR(200) | NULL | 商品描述 |
| `points_required` | INT | NOT NULL | 所需积分 |
| `stock` | INT | DEFAULT 0 | 库存数量 |
| `image_url` | VARCHAR(255) | NULL | 商品图片 |
| `status` | TINYINT(1) | DEFAULT 1 | 状态：1-上架, 0-下架 |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| `updated_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP | 更新时间 |

**索引**: `idx_points_products_status`

#### 表: `points_exchanges`（积分兑换记录）

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | 兑换ID |
| `student_id` | INT | FOREIGN KEY → students.id | 学生ID |
| `product_id` | INT | FOREIGN KEY → points_products.id | 商品ID |
| `points_used` | INT | NOT NULL | 消耗积分 |
| `quantity` | INT | DEFAULT 1 | 兑换数量 |
| `status` | TINYINT | DEFAULT 1 | 状态：1-待发货, 2-已发货, 3-已完成, 4-已取消 |
| `address` | VARCHAR(200) | NULL | 收货地址 |
| `operator_id` | INT | FOREIGN KEY → users.id, NULL | 操作人ID |
| `shipped_at` | TIMESTAMP | NULL | 发货时间 |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| `updated_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP | 更新时间 |

**索引**: `idx_points_exchanges_student_id`, `idx_points_exchanges_status`

---

### 2.7 活动管理

#### 表: `activities`（活动表）

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | 活动ID |
| `name` | VARCHAR(100) | NOT NULL | 活动名称 |
| `description` | TEXT | NULL | 活动描述 |
| `start_time` | DATETIME | NULL | 开始时间 |
| `end_time` | DATETIME | NULL | 结束时间 |
| `max_participants` | INT | DEFAULT 0 | 最大参与人数（0表示不限） |
| `status` | TINYINT | DEFAULT 1 | 状态：1-草稿, 2-发布中, 3-已结束 |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| `updated_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP | 更新时间 |

**索引**: `idx_activities_status`

#### 表: `activity_registrations`（活动报名表）

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | 报名记录ID |
| `activity_id` | INT | FOREIGN KEY → activities.id | 关联活动 |
| `student_id` | INT | FOREIGN KEY → students.id | 学生ID |
| `status` | TINYINT | DEFAULT 1 | 状态：1-已报名, 2-已签到, 3-已取消 |
| `registered_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 报名时间 |
| `attended_at` | TIMESTAMP | NULL | 签到时间 |

**唯一约束**: `uk_activity_registrations (activity_id, student_id)`
**索引**: `idx_activity_registrations_activity_id`, `idx_activity_registrations_student_id`, `idx_activity_registrations_status`

---

### 2.8 系统设置

#### 表: `system_settings`（系统参数表）

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | 参数ID |
| `key` | VARCHAR(100) | UNIQUE, NOT NULL | 参数键 |
| `value` | TEXT | NULL | 参数值 |
| `description` | VARCHAR(200) | NULL | 参数描述 |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| `updated_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP | 更新时间 |

**索引**: `idx_system_settings_key`

#### 表: `operation_logs`（操作日志表）

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | 日志ID |
| `user_id` | INT | FOREIGN KEY → users.id, NULL | 操作用户 |
| `action` | VARCHAR(100) | NOT NULL | 操作类型 |
| `module` | VARCHAR(50) | NULL | 操作模块 |
| `description` | TEXT | NULL | 操作描述 |
| `ip_address` | VARCHAR(50) | NULL | IP地址 |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 操作时间 |

**索引**: `idx_operation_logs_user_id`, `idx_operation_logs_module`, `idx_operation_logs_created_at`

#### 表: `backups`（数据备份表）

| 字段名 | 类型 | 约束 | 说明 |
|--------|------|------|------|
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | 备份ID |
| `filename` | VARCHAR(200) | NOT NULL | 备份文件名 |
| `size` | BIGINT | DEFAULT 0 | 文件大小（字节） |
| `status` | TINYINT | DEFAULT 1 | 状态：1-成功, 2-失败 |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

**索引**: `idx_backups_created_at`

---

## 三、表关系图

```mermaid
erDiagram
    users ||--|{ admin_profiles : user_id
    users ||--|{ finance_profiles : user_id
    users ||--|{ teachers : user_id
    users ||--|{ students : user_id
    users ||--|{ parents : user_id
    
    students }o--|| parents : parent_id
    
    course_categories ||--|{ courses : category_id
    teachers ||--|{ courses : teacher_id
    
    students ||--|{ enrollments : student_id
    courses ||--|{ enrollments : course_id
    
    enrollments ||--|{ attendances : enrollment_id
    enrollments ||--|{ hour_changes : enrollment_id
    
    students ||--|{ hour_changes : student_id
    students ||--|{ financial_records : student_id
    teachers ||--|{ financial_records : teacher_id
    enrollments ||--|{ financial_records : enrollment_id
    
    courses ||--|{ homework : course_id
    students ||--|{ homework_submissions : student_id
    homework ||--|{ homework_submissions : homework_id
    
    students ||--|{ point_records : student_id
    students ||--|{ points_exchanges : student_id
    points_products ||--|{ points_exchanges : product_id
    
    students ||--|{ activity_registrations : student_id
    activities ||--|{ activity_registrations : activity_id
    
    students ||--|{ bills : student_id
    enrollments ||--|{ bills : enrollment_id
```

---

## 四、ER关系说明

| 关系 | 说明 |
|------|------|
| `users` → `admin_profiles` | 1对1，管理员账号与个人信息 |
| `users` → `finance_profiles` | 1对1，财务账号与个人信息 |
| `users` → `teachers` | 1对1，教师账号与教师信息 |
| `users` → `students` | 1对1，学生账号与学生信息 |
| `users` → `parents` | 1对1，家长账号与家长信息 |
| `students` → `parents` | 多对1，学生关联家长 |
| `courses` → `course_categories` | 多对1，课程属于一个分类 |
| `courses` → `teachers` | 多对1，课程由一位教师授课 |
| `enrollments` → `students` | 多对1，学生可报名多门课程 |
| `enrollments` → `courses` | 多对1，课程可被多名学生报名 |
| `attendances` → `enrollments` | 多对1，报名记录有多条考勤 |
| `homework` → `courses` | 多对1，课程有多个作业 |
| `homework_submissions` → `homework` | 多对1，作业有多条提交记录 |
| `homework_submissions` → `students` | 多对1，学生可提交多个作业 |
| `activity_registrations` → `activities` | 多对1，活动有多名参与者 |
| `activity_registrations` → `students` | 多对1，学生可参加多个活动 |
| `financial_records` → `students/teachers/enrollments` | 多对多，财务记录关联多方 |

---

## 五、数据库初始化建议

### 5.1 初始数据

**course_categories（课程分类）**:
| name | code | sort_order |
|------|------|------------|
| Scratch | SCR | 1 |
| Python | PY | 2 |
| C++ | CPP | 3 |
| 机器人 | ROBOT | 4 |
| 信息学奥赛 | OI | 5 |

**users（初始管理员）**:
| username | role |
|----------|------|
| admin | super_admin |

**system_settings（系统参数）**:
| key | value | description |
|-----|-------|-------------|
| point_expire_days | 365 | 积分有效期（天） |
| default_hour_price | 100 | 默认课时单价（元） |
| max_attendance_late_minutes | 15 | 迟到阈值（分钟） |

### 5.2 权限设计建议

| 角色 | 权限 |
|------|------|
| super_admin | 全部权限 |
| admin | 用户管理、课程管理、教学管理、活动管理、系统设置 |
| finance | 财务管理、积分管理、账单管理 |
| teacher | 考勤管理、作业管理、查看自己的学生、积分发放 |
| student | 查看自己的课程、作业、积分、兑换商品 |
| parent | 查看孩子学习进度、课时消耗、在线缴费、接收报告 |

---

## 六、性能优化建议

### 6.1 索引优化
- 经常用于查询条件的字段添加索引
- 外键字段自动建立索引
- 复合索引用于多条件查询
- 时间字段添加索引便于范围查询

### 6.2 查询优化
- 使用 JOIN 代替子查询
- 避免 SELECT *，只查询需要的字段
- 使用 LIMIT 限制返回数量
- 对大数据量表进行分页查询

### 6.3 数据清理
- 定期清理过期的 session 数据
- 归档历史数据到备份表
- 定期重建索引优化查询性能
- 设置日志保留期限，定期清理历史日志

---

## 七、版本记录

| 版本 | 日期 | 更新内容 |
|------|------|----------|
| 1.0 | 2026-04-30 | 初始版本 |
| 2.0 | 2026-04-30 | 新增家长角色、作业管理、活动管理、系统设置模块 |