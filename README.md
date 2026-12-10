# AI心理助手（mental-health-admin）测试项目

[![API Automation Test](https://github.com/xy-b612/mental-health-admin-test/actions/workflows/api-test.yml/badge.svg)](https://github.com/xy-b612/mental-health-admin-test/actions/workflows/api-test.yml)

📊 **[在线测试报告](https://xy-b612.github.io/mental-health-admin-test/)**

🔁 CI：push / PR 触发，每天 02:17（北京时间）自动巡检；运行证据见 [doc/evidence/](doc/evidence/)。

> 针对 mental-health-admin（Vue 3 心理健康平台）的完整测试产出物，包含**手工功能测试** + **接口自动化测试**（pytest + requests）。

## 📁 目录结构

```
├── doc/                     # 测试文档
│   ├── mental-health-admin需求规格说明书.md
│   ├── mental-health-admin测试计划.md
│   ├── AI心理助手测试点.xmind
│   ├── mental-health-admin测试用例-登录权限模块.md
│   ├── mental-health-admin测试用例-AI心理咨询模块.md
│   ├── mental-health-admin测试用例-情绪日记模块.md
│   ├── mental-health-admin测试用例-知识文章管理模块.md
│   ├── mental-health-admin测试总结报告.md
│   ├── mental-health-admin接口测试用例.md
│   ├── mental-health-admin接口自动化总结报告.md
│   ├── 功能测试用例.xlsx
│   ├── 接口测试用例.xlsx
│   ├── 缺陷记录.md
│   └── evidence/            # CI 运行截图
├── api_automation/          # 接口自动化脚本
│   ├── config.py            # 配置（接口地址 + 测试账号）
│   ├── conftest.py          # 登录拿 token 的 fixture
│   ├── test_user.py         # 用户接口（登录/登出）
│   ├── test_register.py     # 注册接口
│   ├── test_diary.py        # 情绪日记接口
│   ├── test_article.py      # 知识文章接口
│   ├── test_session.py      # 心理咨询接口
│   └── allure-report.html   # Allure 可视化测试报告（单文件，双击打开）
└── image/                   # 精选测试截图（25 张）
```

## 🧪 功能测试（手工）

| 模块 | 用例数 | 通过 | 未通过 |
|------|--------|------|------|
| 登录认证与权限隔离 | 11 | 10 | 1 |
| AI 心理咨询（SSE 流式） | 16 | 13 | 3 |
| 情绪日记 | 9 | 8 | 1 |
| 知识文章管理 | 15 | 13 | 2 |

## 🤖 接口自动化（pytest + requests）

### 环境准备

```bash
pip install requests pytest allure-pytest
# Allure 命令行工具需单独安装：https://github.com/allure-framework/allure2/releases
```

### 配置测试账号

本地在 `api_automation/config_local.py`（已 gitignore）配置两个账号：

```python
ADMIN_USERNAME = "管理员账号"
ADMIN_PASSWORD = "管理员密码"
USER_USERNAME = "普通用户账号"
USER_PASSWORD = "普通用户密码"
```

CI 中通过 4 个 GitHub Secrets 注入：`ADMIN_USERNAME` / `ADMIN_PASSWORD` / `USER_USERNAME` / `USER_PASSWORD`。

### 运行

```bash
cd api_automation
pytest -v                                          # 运行所有用例
pytest --alluredir=./allure-results                # 运行并生成 Allure 数据
allure generate ./allure-results -o ./allure-report --single-file   # 生成单文件 HTML 报告
```

> 用例按 `@allure.feature`（模块）+ `@allure.story`（子功能）分层，报告可按模块/严重级别筛选。

### 覆盖范围

- **16 个 REST CRUD 接口，45 条用例**
- 覆盖维度：正常 / 异常参数 / 边界 / 鉴权（无 token）/ 不存在资源 / **纵向越权**
- 执行结果：**36 通过 / 9 预期失败（xfail）**（均为缺陷证据，用于缺陷回归）
- 角色覆盖：管理员（后台功能）+ 普通用户（前台功能 + 权限验证）
- 未纳入自动化（已手工覆盖）：SSE 流式、AI 情绪分析、数据统计、分类树、文件上传

## 🐛 缺陷清单（摘要）

| ID | 缺陷 | 等级 |
|----|------|------|
| BUG-001 | 注册邮箱格式未校验 | C |
| BUG-002 | 断网/超时暴露底层错误，无友好提示 | C |
| BUG-003 | 超长输入无字数提示 | D |
| BUG-004 | 情绪日记核心字段无必填校验 | C |
| BUG-005 | 知识文章必填校验前端未生效 | C |
| BUG-006 | 登出接口无 token 鉴权 | C |
| BUG-007 | 注册缺 email 也可成功 | C |
| BUG-008 | 查询不存在的会话返回成功 + null | D |
| BUG-009 | sessionId 与接口期望格式不一致 | D |
| **BUG-010** | **纵向越权：普通用户可创建后台文章** | **B** |
| **BUG-011** | **日记后台接口越权：普通用户可读/删全部日记** | **B** |

> 完整记录（来源、关联用例、复测方式）见 [缺陷记录](doc/缺陷记录.md)。

## 🛠 技术栈

- Python 3.10 + pytest + requests
- Allure（可视化测试报告，feature/story 分层）
- 被测系统：Vue 3 心理健康平台（后端为课程方部署的外部服务）
