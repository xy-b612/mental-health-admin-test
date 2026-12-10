# -*- coding: utf-8 -*-
"""接口自动化配置

账号来源优先级：
1. config_local.py（本地开发用，已 gitignore，不入库）
2. 环境变量（CI 中由 GitHub Secrets 注入）
3. 占位符（默认，未配置时登录会失败并给出提示）
"""

import os

# 后端接口地址（带 /api 前缀，前端通过 Vite 代理转发到这里）
BASE_URL = os.getenv("BASE_URL", "http://159.75.169.224:1235/api")

# 双账号：管理员（后台功能）+ 普通用户（前台功能 / 权限验证）
try:
    # 本地开发：config_local.py 不入库
    from config_local import (  # type: ignore
        ADMIN_USERNAME, ADMIN_PASSWORD,
        USER_USERNAME, USER_PASSWORD,
    )
except ImportError:
    ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "")
    ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "")
    USER_USERNAME = os.getenv("USER_USERNAME", "")
    USER_PASSWORD = os.getenv("USER_PASSWORD", "")

# 成功业务码（注意：是字符串，不是数字）
CODE_SUCCESS = "200"
