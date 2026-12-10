# -*- coding: utf-8 -*-
"""pytest 公共 fixture：管理员 / 普通用户各登录一次，供用例按角色复用"""
import pytest
import requests

from config import (
    BASE_URL, CODE_SUCCESS,
    ADMIN_USERNAME, ADMIN_PASSWORD,
    USER_USERNAME, USER_PASSWORD,
)


def _login(username, password, role_name):
    """登录并返回 (token, userType)，失败时给出明确提示"""
    assert username and password, f"{role_name}账号未配置：检查 config_local.py 或环境变量"
    resp = requests.post(
        BASE_URL + "/user/login",
        json={"username": username, "password": password},
        timeout=10,
    )
    data = resp.json()
    assert data["code"] == CODE_SUCCESS, f"{role_name}登录失败：{data}"
    return data["data"]["token"], data["data"]["userInfo"].get("userType")


@pytest.fixture(scope="session")
def admin_token():
    """管理员 token（userType=2），用于后台功能用例"""
    token, user_type = _login(ADMIN_USERNAME, ADMIN_PASSWORD, "管理员")
    assert user_type == 2, f"管理员账号 userType 应为 2，实际 {user_type}"
    return token


@pytest.fixture(scope="session")
def user_token():
    """普通用户 token（userType=1），用于前台功能与权限用例"""
    token, user_type = _login(USER_USERNAME, USER_PASSWORD, "普通用户")
    assert user_type == 1, f"普通用户账号 userType 应为 1，实际 {user_type}"
    return token
