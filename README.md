# 数据库课程设计——企业人事管理系统

基于 Python Flask 的企业人事管理系统，覆盖员工、部门、岗位、考勤、薪资、培训和系统用户管理等功能。

## 技术栈

| 层次 | 技术 | 说明 |
|------|------|------|
| 后端框架 | Python 3 + Flask 3.0 | 应用核心框架 |
| ORM | Flask-SQLAlchemy 3.1 + PyMySQL | 数据库访问层 |
| 认证 | Flask-Login 0.6 + PyCryptoDome RSA | 会话管理与登录加密 |
| 前端 | Layui 2.x + ECharts | 管理后台 UI 与图表 |
| 数据库 | MySQL 8.0 | 数据存储 |

## 项目结构

```
.
├── run.py                  # 应用入口
├── config.py               # 配置（数据库连接、RSA 密钥路径、SECRET_KEY）
├── requirements.txt        # Python 依赖
├── init.sql                # 数据库初始化脚本（建表、数据、视图、触发器）
├── .gitignore
├── keys/
│   ├── publicKey.pem       # RSA 公钥（前端加密用）
│   └── privateKey.pem      # RSA 私钥（后端解密用）
├── app/
│   ├── __init__.py          # 应用工厂 create_app()
│   ├── extensions.py        # Flask 扩展初始化（db, login_manager）
│   ├── models/              # SQLAlchemy 数据模型
│   │   ├── employee.py      # 员工模型
│   │   ├── department.py    # 部门模型
│   │   ├── job.py           # 岗位（职位）模型
│   │   ├── attendance.py    # 考勤记录模型
│   │   ├── salary.py        # 薪资记录模型
│   │   ├── training.py      # 培训项目模型
│   │   ├── employee_training.py  # 员工-培训关联模型
│   │   └── user.py          # 系统用户模型（Flask-Login UserMixin）
│   ├── blueprints/          # Flask 蓝图（路由 + 业务逻辑）
│   │   ├── auth.py          # 认证模块（登录/登出/RSA公钥/用户CRUD）
│   │   ├── employee.py      # 员工信息管理
│   │   ├── department.py    # 部门管理
│   │   ├── job.py           # 岗位管理
│   │   ├── attendance.py    # 考勤管理
│   │   ├── salary.py        # 薪资管理
│   │   ├── training.py      # 培训项目管理
│   │   ├── employee_training.py  # 员工培训关联管理
│   │   └── employee_view.py # 员工个人门户（查看信息/打卡）
│   ├── utils/
│   │   ├── response.py      # Layui 格式响应封装
│   │   ├── decorators.py    # 权限装饰器（admin_required）
│   │   └── rsa_utils.py     # RSA 解密工具
│   ├── templates/           # Jinja2 模板
│   │   ├── user/login.html       # 登录页
│   │   ├── manage/manage_index.html  # 管理后台主页
│   │   └── employee/index.html   # 员工门户主页
│   └── static/              # 静态资源
│       ├── views/           # Layui HTML 页面（23个管理页面）
│       │   ├── manage/      # 管理后台页面
│       │   ├── employee/    # 员工端页面
│       │   └── edit/        # 新增/编辑表单页面
│       ├── layui/           # Layui 前端框架
│       ├── echarts/         # ECharts 图表库
│       ├── jsencrypt-master/ # JSEncrypt RSA 前端加密库
│       └── assets/          # 登录页 CSS/背景图
```

## 快速开始

### 环境要求

- Python 3.8+
- MySQL 8.0
- pip

### 1. 初始化数据库

```bash
mysql -uroot -p123456 < init.sql
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 启动应用

```bash
python3 run.py
```

应用默认监听 `http://0.0.0.0:5000`，打开浏览器访问即可。

### 4. 登录

- **管理员入口**：访问 `/manage`，使用管理员账号登录后自动跳转
- **员工入口**：访问 `/employee`，使用员工账号登录后自动跳转
- 登录页使用 RSA 公钥加密用户名和密码后再提交

## 默认账号

| 角色 | 用户名 | 密码 | 说明 |
|------|--------|------|------|
| 管理员 | admin | admin123 | 最高权限，可管理所有模块 |
| 员工 | zhangwei | 123456 | 员工 1001（张伟），仅可查看个人信息和打卡 |
| 员工 | wangfang | 123456 | 员工 1002（王芳） |
| ... | ... | 123456 | init.sql 中预设了 50+ 个员工账号，用户名均为姓名拼音 |

## API 文档

所有接口使用 POST 请求（Layui 表格默认方式），响应格式为 `{code: 0, msg: "...", count: N, data: [...]}`。

### 认证模块 `/api/auth`

| 接口 | 方法 | 说明 | 权限 |
|------|------|------|------|
| `/api/auth/login` | GET/POST | 登录页面渲染 / 登录处理 | 公开 |
| `/api/auth/logout` | GET | 退出登录 | 已登录 |
| `/api/auth/public-key` | GET | 获取 RSA 公钥 | 公开 |
| `/api/auth/users` | GET/POST | 查询所有系统用户 | 管理员 |
| `/api/auth/users/add` | POST | 新增用户 | 管理员 |
| `/api/auth/users/delete` | POST | 删除用户 | 管理员 |
| `/api/auth/users/update` | POST | 更新用户信息 | 管理员 |

### 员工管理 `/api/employees`

| 接口 | 方法 | 说明 | 权限 |
|------|------|------|------|
| `/api/employees` | GET/POST | 查询所有员工（按部门/岗位筛选） | 管理员 |
| `/api/employees/filter` | GET/POST | 多条件筛选员工 | 管理员 |
| `/api/employees/add` | POST | 新增员工 | 管理员 |
| `/api/employees/delete` | POST | 删除员工 | 管理员 |
| `/api/employees/update` | POST | 更新员工信息 | 管理员 |

### 部门管理 `/api/departments`

| 接口 | 方法 | 说明 | 权限 |
|------|------|------|------|
| `/api/departments` | GET/POST | 查询所有部门（含员工数） | 管理员 |
| `/api/departments/emp-list` | GET/POST | 查询部门下员工列表 | 管理员 |
| `/api/departments/add` | POST | 新增部门 | 管理员 |
| `/api/departments/delete` | POST | 删除部门 | 管理员 |
| `/api/departments/update` | POST | 更新部门信息 | 管理员 |

### 岗位管理 `/api/jobs`

| 接口 | 方法 | 说明 | 权限 |
|------|------|------|------|
| `/api/jobs` | GET/POST | 查询所有岗位 | 管理员 |
| `/api/jobs/add` | POST | 新增岗位 | 管理员 |
| `/api/jobs/delete` | POST | 删除岗位 | 管理员 |
| `/api/jobs/update` | POST | 更新岗位信息 | 管理员 |

### 考勤管理 `/api/attendances`

| 接口 | 方法 | 说明 | 权限 |
|------|------|------|------|
| `/api/attendances` | GET/POST | 查询所有考勤记录（含迟到/早退标记） | 管理员 |
| `/api/attendances/delete` | POST | 删除考勤记录 | 管理员 |
| `/api/attendances/old` | POST | 删除一周前的旧记录 | 管理员 |
| `/api/attendances/weekly-stats` | GET/POST | 最近7天考勤统计（ECharts用） | 管理员 |
| `/api/attendances/log-type-count` | GET/POST | 打卡类型统计 | 管理员 |

### 薪资管理 `/api/salaries`

| 接口 | 方法 | 说明 | 权限 |
|------|------|------|------|
| `/api/salaries` | GET/POST | 查询所有薪资记录 | 管理员 |
| `/api/salaries/add` | POST | 新增薪资记录 | 管理员 |
| `/api/salaries/delete` | POST | 删除薪资记录 | 管理员 |
| `/api/salaries/update` | POST | 更新薪资记录 | 管理员 |

### 培训管理 `/api/trainings`

| 接口 | 方法 | 说明 | 权限 |
|------|------|------|------|
| `/api/trainings` | GET/POST | 查询所有培训项目 | 管理员 |
| `/api/trainings/add` | POST | 新增培训项目 | 管理员 |
| `/api/trainings/delete` | POST | 删除培训项目 | 管理员 |
| `/api/trainings/update` | POST | 更新培训项目信息 | 管理员 |

### 员工培训关联 `/api/employee-trainings`

| 接口 | 方法 | 说明 | 权限 |
|------|------|------|------|
| `/api/employee-trainings` | GET/POST | 查询所有员工培训记录 | 管理员 |
| `/api/employee-trainings/emp` | GET/POST | 按员工查询培训记录 | 管理员 |
| `/api/employee-trainings/add` | POST | 添加员工培训关联 | 管理员 |
| `/api/employee-trainings/delete` | POST | 删除员工培训关联 | 管理员 |

### 员工门户 `/api/employee-portal`

| 接口 | 方法 | 说明 | 权限 |
|------|------|------|------|
| `/api/employee-portal/profile` | POST | 获取当前员工个人信息+最新薪资 | 已登录 |
| `/api/employee-portal/clock-in` | POST | 上班打卡 | 已登录 |
| `/api/employee-portal/clock-out` | POST | 下班打卡 | 已登录 |

## 架构说明

### 应用工厂模式

`app/__init__.py` 中的 `create_app()` 采用 Flask 应用工厂模式，初始化数据库、登录管理器、注册蓝图和视图路由。

### 蓝图组织

9 个 Flask Blueprint 按模块划分，每个蓝图负责一组相关功能：
- 认证蓝图处理登录/登出/用户管理
- 业务蓝图（employee/department/job/attendance/salary/training/employee_training）提供 CRUD 接口
- 员工门户蓝图提供员工个人数据查询和打卡功能

### 认证与权限

- 使用 Flask-Login 管理用户会话
- 登录流程：前端 JSEncrypt RSA 加密 → 后端 RSA 解密 → MD5 哈希 → 数据库校验
- `admin_required` 装饰器保护管理端接口，普通员工无法访问
- 用户模型区分 `permission_level`：1=管理员，0=普通员工

### 数据模型

8 个 SQLAlchemy 模型映射 MySQL 表：
- `employee` 关联 `job`（岗位）、`department`（部门）
- `attendance`、`salary`、`employee_training` 通过外键关联 `employee`
- `user_info` 表通过 `employee_id` 关联员工

### 前端

- 管理后台使用 Layui 表格组件（table.render）展示数据，通过 POST 请求与后端交互
- 员工门户页面展示个人信息和打卡功能
- ECharts 图表用于考勤周统计展示

## 配置

通过 `config.py` 或环境变量配置：

| 配置项 | 环境变量 | 默认值 |
|--------|----------|--------|
| SECRET_KEY | SECRET_KEY | personnel-management-secret-key-2024 |
| 数据库连接 | DATABASE_URL | mysql+pymysql://root:123456@localhost:3306/personnel_management |
| RSA 私钥路径 | - | keys/privateKey.pem |
| RSA 公钥路径 | - | keys/publicKey.pem |

# 特别说明

本课程设计基于[Marverlises/Enterprise_Personnel_Management_System: 数据库课程设计——企业人事管理系统](https://github.com/Marverlises/Enterprise_Personnel_Management_System)二改该仓库为python flask框架
