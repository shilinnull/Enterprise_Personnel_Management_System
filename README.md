# 企业人事管理系统

这是一个数据库课程设计项目，目标是实现一个可运行的企业人事管理系统，覆盖员工、部门、岗位、考勤、薪资、培训和系统用户管理等功能。

## 项目简介

项目采用传统 Java Web 架构，前端以 JSP/HTML 为主，后端通过 Servlet + Service + DAO 组织业务逻辑，数据库使用 MySQL。


## 功能模块

- 员工信息管理
- 部门信息管理
- 岗位信息管理
- 考勤状况管理
- 员工薪资管理
- 员工培训管理
- 系统用户管理
- 普通员工个人视图

## 技术栈

- Java 11
- Tomcat 8.0.50
- MySQL 8.0.45
- Druid 连接池
- Gson
- jQuery / Bootstrap / Layui

## 项目结构

- `src/`：后端 Java 源码和数据库连接配置
- `web/`：前端页面、JSP、静态资源和 `WEB-INF`
- `init.sql`：已整理好的数据库初始化脚本
- `使用的sql语句.sql`：原始课程设计 SQL 过程记录，包含建表、触发器和示例数据

## 运行环境

下面是我在当前环境中验证通过的运行配置：

- Tomcat：`/home/shilin/tomcat8/apache-tomcat-8.0.50`
- 项目访问地址：`http://127.0.0.1:8080/Enterprise_Personnel_Management_System/`
- 数据库：`personnel_management`
- MySQL 账号：`root`
- MySQL 密码：`123456`

## 数据库初始化

推荐直接执行仓库根目录下的 `init.sql`。

```bash
mysql -uroot -p123456 < init.sql
```

说明：

- 该脚本会先删除并重建 `personnel_management` 数据库。
- 脚本已按表依赖顺序整理，可以直接执行。

## 本地运行步骤

1. 安装 JDK 11。
2. 安装 Tomcat 8.0.50。
3. 初始化 MySQL 数据库。
4. 将项目编译到 `web/WEB-INF/classes`。
5. 把 `web/` 目录部署到 Tomcat 的 `webapps/` 下。
6. 启动 Tomcat，访问项目地址。

如果你已经使用当前环境中的配置，可以直接访问：

`http://127.0.0.1:8080/Enterprise_Personnel_Management_System/`

## 默认账号

管理员：

- 账号：`admin`
- 密码：`admin123`

## 重要说明

- 登录页会先访问 RSA 公钥接口，再进行前端加密提交。
- 当前项目已修正原来写死的部署路径问题，不再依赖 `sql_design`。
- 当前项目已修正数据库驱动配置，适配 MySQL 8。
- 如果外部 CDN 无法访问，登录页里的 Bootstrap / jQuery 静态资源可能加载失败，但核心后端功能不受影响。

## 当前验证状态

- 数据库初始化成功
- Tomcat 启动成功
- 首页访问正常
- 管理员账号已可登录后台

## 参考文件

- 数据库初始化脚本：`init.sql`
- 原始 SQL 记录：`使用的sql语句.sql`
- 登录页面：`web/views/user/login.jsp`
- RSA 接口：`src/com/by/coursedesign/web/RSAServlet.java`
- 数据库配置：`src/druid.properties`
- 数据库配置：`src/druidClient.properties`
