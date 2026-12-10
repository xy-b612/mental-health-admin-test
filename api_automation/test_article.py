# 知识文章接口自动化测试
import allure
import pytest
import requests
from config import BASE_URL, CODE_SUCCESS


@allure.feature("知识文章")
@allure.story("文章分页")
@allure.title("IF_ARTICLE_001 文章分页查询")
@allure.severity(allure.severity_level.NORMAL)
def test_article_page(admin_token):
    """IF_ARTICLE_001 获取文章分页列表"""
    resp = requests.get(
        BASE_URL + "/knowledge/article/page",
        headers={"token": admin_token},
        params={"pageNum": 1, "pageSize": 10},
        timeout=10,
    )
    assert resp.status_code == 200, f"HTTP状态异常：{resp.status_code}"
    data = resp.json()
    assert data["code"] == CODE_SUCCESS, f"获取文章分页列表失败：{data}"


@allure.feature("知识文章")
@allure.story("文章分页")
@allure.title("IF_ARTICLE_002 文章分页边界（pageNum=0）")
@allure.severity(allure.severity_level.MINOR)
def test_article_page_samllPage(admin_token):
    """IF_ARTICLE_002 获取文章分页列表-小页码"""
    resp = requests.get(
        BASE_URL + "/knowledge/article/page",
        headers={"token": admin_token},
        params={"pageNum": 0, "pageSize": 10},
        timeout=10,
    )
    assert resp.status_code == 200, f"HTTP状态异常：{resp.status_code}"
    data = resp.json()
    assert data["code"] == CODE_SUCCESS, f"获取文章分页列表失败：{data}"


@allure.feature("知识文章")
@allure.story("文章详情")
@allure.title("IF_ARTICLE_003 查询存在的文章详情")
@allure.severity(allure.severity_level.NORMAL)
def test_article_detail(admin_token):
    """IF_ARTICLE_003 获取存在id的文章详情"""
    with allure.step("1. 创建文章，获取 article_id"):
        create_resp = requests.post(
            BASE_URL + "/knowledge/article",
            headers={"token": admin_token},
            json={
                "title": "测试文章",
                "categoryId": 1,
                "content": "测试内容",
                "summary": "测试摘要",
            },
            timeout=10,
        )
        assert create_resp.status_code == 200, f"HTTP状态异常：{create_resp.status_code}"
        data = create_resp.json()
        assert data["code"] == CODE_SUCCESS, f"新增文章失败：{data}"
        article_id = data["data"]["id"]

    with allure.step("2. 查询该文章详情，断言成功"):
        resp = requests.get(
            BASE_URL + f"/knowledge/article/{article_id}",
            headers={"token": admin_token},
            timeout=10,
        )
        assert resp.status_code == 200, f"HTTP状态异常：{resp.status_code}"
        data = resp.json()
        assert data["code"] == CODE_SUCCESS, f"获取文章详情失败：{data}"


@allure.feature("知识文章")
@allure.story("文章详情")
@allure.title("IF_ARTICLE_004 查询不存在的文章详情")
@allure.severity(allure.severity_level.NORMAL)
def test_article_detail_emptyId(admin_token):
    """IF_ARTICLE_004 不存在id的文章详情"""
    resp = requests.get(
        BASE_URL + "/knowledge/article/10000000000000000000000000000000",
        headers={"token": admin_token},
        timeout=10,
    )
    assert resp.status_code == 200  # 后端统一 200
    data = resp.json()
    assert data["code"] != CODE_SUCCESS  # 业务失败


@allure.feature("知识文章")
@allure.story("新增文章")
@allure.title("IF_ARTICLE_005 正常新增文章")
@allure.severity(allure.severity_level.NORMAL)
def test_article_create(admin_token):
    """IF_ARTICLE_005 正常新增文章"""
    resp = requests.post(
        BASE_URL + "/knowledge/article",
        headers={"token": admin_token},
        json={
            "title": "测试文章",
            "categoryId": 1,
            "content": "测试内容",
            "summary": "测试摘要",
        },
        timeout=10,
    )
    data = resp.json()
    assert data["code"] == CODE_SUCCESS, f"新增文章失败：{data}"
    assert data["data"]["id"], "返回文章id为空"


@allure.feature("知识文章")
@allure.story("新增文章")
@allure.title("IF_ARTICLE_006 标题为空新增（BUG-005）")
@allure.severity(allure.severity_level.NORMAL)
@allure.description("已知缺陷：前端必填校验未生效，空标题可创建文章；后端有校验兜底，本用例断言后端行为")
def test_article_create_emptyTitle(admin_token):
    """IF_ARTICLE_006 标题为空"""
    resp = requests.post(
        BASE_URL + "/knowledge/article",
        headers={"token": admin_token},
        json={
            "categoryId": 1,
            "content": "测试内容",
            "summary": "测试摘要",
        },
        timeout=10,
    )
    data = resp.json()
    assert data["code"] != CODE_SUCCESS, f"标题为空，但是文章提交成功：{data}"


@allure.feature("知识文章")
@allure.story("新增文章")
@allure.title("IF_ARTICLE_007 内容为空新增（BUG-005）")
@allure.severity(allure.severity_level.NORMAL)
@allure.description("已知缺陷：前端必填校验未生效，空内容可创建文章；后端有校验兜底，本用例断言后端行为")
def test_article_create_emptyContent(admin_token):
    """IF_ARTICLE_007 内容为空"""
    resp = requests.post(
        BASE_URL + "/knowledge/article",
        headers={"token": admin_token},
        json={
            "title": "测试文章",
            "categoryId": 1,
            "summary": "测试摘要",
        },
        timeout=10,
    )
    data = resp.json()
    assert data["code"] != CODE_SUCCESS, f"内容为空，但是文章提交成功：{data}"


@allure.feature("知识文章")
@allure.story("修改文章")
@allure.title("IF_ARTICLE_008 修改存在的文章")
@allure.severity(allure.severity_level.NORMAL)
def test_article_change(admin_token):
    """IF_ARTICLE_008 更新存在id的文章"""
    with allure.step("1. 创建文章，获取 article_id"):
        create_resp = requests.post(
            BASE_URL + "/knowledge/article",
            headers={"token": admin_token},
            json={
                "title": "测试文章",
                "categoryId": 1,
                "content": "测试内容",
                "summary": "测试摘要",
            },
            timeout=10,
        )
        assert create_resp.status_code == 200, f"HTTP状态异常：{create_resp.status_code}"
        data = create_resp.json()
        assert data["code"] == CODE_SUCCESS, f"新增文章失败：{data}"
        article_id = data["data"]["id"]

    with allure.step("2. 修改文章，断言修改成功"):
        update_resp = requests.put(
            BASE_URL + f"/knowledge/article/{article_id}",
            headers={"token": admin_token},
            json={
                "title": "更新后的测试文章",
                "categoryId": 1,
                "content": "更新后的测试内容",
                "summary": "更新后的测试摘要",
            },
            timeout=10,
        )
        assert update_resp.status_code == 200, f"HTTP状态异常：{update_resp.status_code}"
        data = update_resp.json()
        assert data["code"] == CODE_SUCCESS, f"更新文章失败：{data}"


@allure.feature("知识文章")
@allure.story("修改文章")
@allure.title("IF_ARTICLE_009 修改不存在的文章")
@allure.severity(allure.severity_level.NORMAL)
def test_article_change_emptyId(admin_token):
    """IF_ARTICLE_009 更新不存在id的文章"""
    resp = requests.put(
        BASE_URL + "/knowledge/article/10000000000000000000000000000000",
        headers={"token": admin_token},
        json={
            "title": "更新后的测试文章",
            "categoryId": 1,
            "content": "更新后的测试内容",
            "summary": "更新后的测试摘要",
        },
        timeout=10,
    )
    assert resp.status_code == 200
    data = resp.json()
    assert data["code"] != CODE_SUCCESS


@allure.feature("知识文章")
@allure.story("上下架")
@allure.title("IF_ARTICLE_010 上架文章")
@allure.severity(allure.severity_level.NORMAL)
def test_article_up(admin_token):
    """IF_ARTICLE_010 上架文章"""
    with allure.step("1. 创建文章，获取 article_id"):
        create_resp = requests.post(
            BASE_URL + "/knowledge/article",
            headers={"token": admin_token},
            json={
                "title": "测试文章",
                "categoryId": 1,
                "content": "测试内容",
                "summary": "测试摘要",
            },
            timeout=10,
        )
        assert create_resp.status_code == 200, f"HTTP状态异常：{create_resp.status_code}"
        data = create_resp.json()
        assert data["code"] == CODE_SUCCESS, f"新增文章失败：{data}"
        article_id = data["data"]["id"]

    with allure.step("2. 上架文章（status=1），断言成功"):
        up_resp = requests.put(
            BASE_URL + f"/knowledge/article/{article_id}/status",
            headers={"token": admin_token},
            json={"status": 1},
            timeout=10,
        )
        assert up_resp.status_code == 200, f"HTTP状态异常：{up_resp.status_code}"
        data = up_resp.json()
        assert data["code"] == CODE_SUCCESS, f"上架文章失败：{data}"


@allure.feature("知识文章")
@allure.story("上下架")
@allure.title("IF_ARTICLE_011 下架文章")
@allure.severity(allure.severity_level.NORMAL)
def test_article_down(admin_token):
    """IF_ARTICLE_011 下架文章"""
    with allure.step("1. 创建文章，获取 article_id"):
        create_resp = requests.post(
            BASE_URL + "/knowledge/article",
            headers={"token": admin_token},
            json={
                "title": "测试文章",
                "categoryId": 1,
                "content": "测试内容",
                "summary": "测试摘要",
            },
            timeout=10,
        )
        assert create_resp.status_code == 200, f"HTTP状态异常：{create_resp.status_code}"
        data = create_resp.json()
        assert data["code"] == CODE_SUCCESS, f"新增文章失败：{data}"
        article_id = data["data"]["id"]

    with allure.step("2. 下架文章（status=2），断言成功"):
        down_resp = requests.put(
            BASE_URL + f"/knowledge/article/{article_id}/status",
            headers={"token": admin_token},
            json={"status": 2},
            timeout=10,
        )
        assert down_resp.status_code == 200, f"HTTP状态异常：{down_resp.status_code}"
        data = down_resp.json()
        assert data["code"] == CODE_SUCCESS, f"下架文章失败：{data}"


@allure.feature("知识文章")
@allure.story("删除文章")
@allure.title("IF_ARTICLE_012 删除存在的文章")
@allure.severity(allure.severity_level.NORMAL)
def test_article_delete(admin_token):
    """IF_ARTICLE_012 删除存在id文章"""
    with allure.step("1. 创建文章，获取 article_id"):
        create_resp = requests.post(
            BASE_URL + "/knowledge/article",
            headers={"token": admin_token},
            json={
                "title": "测试文章",
                "categoryId": 1,
                "content": "测试内容",
                "summary": "测试摘要",
            },
            timeout=10,
        )
        assert create_resp.status_code == 200, f"HTTP状态异常：{create_resp.status_code}"
        data = create_resp.json()
        assert data["code"] == CODE_SUCCESS, f"新增文章失败：{data}"
        article_id = data["data"]["id"]

    with allure.step("2. 删除文章，断言删除成功"):
        resp = requests.delete(
            BASE_URL + f"/knowledge/article/{article_id}",
            headers={"token": admin_token},
            timeout=10,
        )
        assert resp.status_code == 200, f"HTTP状态异常：{resp.status_code}"
        data = resp.json()
        assert data["code"] == CODE_SUCCESS, f"删除文章失败：{data}"


@allure.feature("知识文章")
@allure.story("删除文章")
@allure.title("IF_ARTICLE_013 删除不存在的文章")
@allure.severity(allure.severity_level.NORMAL)
def test_article_delete_emptyId(admin_token):
    """IF_ARTICLE_013 删除不存在id文章"""
    resp = requests.delete(
        BASE_URL + "/knowledge/article/10000000000000000000000000000000",
        headers={"token": admin_token},
        timeout=10,
    )
    assert resp.status_code == 200
    data = resp.json()
    assert data["code"] != CODE_SUCCESS

@pytest.mark.xfail(reason="已知缺陷 BUG-010：纵向越权",strict=True)
@allure.feature("知识文章")
@allure.story("权限校验（越权）")
@allure.title("IF_ARTICLE_014 普通用户越权新增文章（BUG-010）")
@allure.severity(allure.severity_level.CRITICAL)
@allure.description(
    "已知缺陷：后端未校验角色，普通用户（userType=1）可通过接口创建后台文章。"
    "本用例持续红，用于缺陷回归。注意：用例前提是 config.py 中配置的账号为普通用户"
)
def test_article_create_by_normal_user(user_token):
    """IF_ARTICLE_014 用普通用户 Token 调 POST /knowledge/article，预期应被拒绝"""
    resp = requests.post(
        BASE_URL + "/knowledge/article",
        headers={"token": user_token},
        json={
            "title": "普通用户测试文章",
            "categoryId": 1,
            "content": "测试内容",
            "summary": "测试摘要",
        },
        timeout=10,
    )
    assert resp.status_code == 200, f"HTTP状态异常：{resp.status_code}"
    data = resp.json()
    assert data["code"] != CODE_SUCCESS, f"普通用户新增文章成功（越权）：{data}"


# ---------- 权限校验（普通用户越权）- 应被拒绝 ----------

@allure.feature("知识文章")
@allure.story("权限校验（越权）")
@allure.title("IF_ARTICLE_015 普通用户修改文章-应被拒绝")
@allure.severity(allure.severity_level.CRITICAL)
def test_article_edit_by_normal_user(user_token, admin_token):
    """管理员创建文章，普通用户尝试修改，应被拒绝"""
    create_resp = requests.post(
        BASE_URL + "/knowledge/article",
        headers={"token": admin_token},
        json={"title": "权限测试_修改", "categoryId": 1,
              "content": "测试内容", "summary": "测试摘要"},
        timeout=10,
    )
    data = create_resp.json()
    assert data["code"] == CODE_SUCCESS, f"管理员创建文章失败：{data}"
    article_id = data["data"]["id"]
    try:
        resp = requests.put(
            BASE_URL + f"/knowledge/article/{article_id}",
            headers={"token": user_token},
            json={"title": "普通用户修改", "categoryId": 1,
                  "content": "普通用户修改", "summary": "普通用户修改"},
            timeout=10,
        )
        assert resp.status_code == 200, f"HTTP状态异常：{resp.status_code}"
        body = resp.json()
        assert body["code"] != CODE_SUCCESS, f"普通用户修改文章成功（越权）：{body}"
    finally:
        requests.delete(BASE_URL + f"/knowledge/article/{article_id}",
                        headers={"token": admin_token}, timeout=10)


@allure.feature("知识文章")
@allure.story("权限校验（越权）")
@allure.title("IF_ARTICLE_016 普通用户上下架文章-应被拒绝")
@allure.severity(allure.severity_level.CRITICAL)
def test_article_status_by_normal_user(user_token, admin_token):
    """管理员创建文章，普通用户尝试下架，应被拒绝"""
    create_resp = requests.post(
        BASE_URL + "/knowledge/article",
        headers={"token": admin_token},
        json={"title": "权限测试_上下架", "categoryId": 1,
              "content": "测试内容", "summary": "测试摘要"},
        timeout=10,
    )
    data = create_resp.json()
    assert data["code"] == CODE_SUCCESS, f"管理员创建文章失败：{data}"
    article_id = data["data"]["id"]
    try:
        resp = requests.put(
            BASE_URL + f"/knowledge/article/{article_id}/status",
            headers={"token": user_token},
            json={"status": 2},
            timeout=10,
        )
        assert resp.status_code == 200, f"HTTP状态异常：{resp.status_code}"
        body = resp.json()
        assert body["code"] != CODE_SUCCESS, f"普通用户上下架文章成功（越权）：{body}"
    finally:
        requests.delete(BASE_URL + f"/knowledge/article/{article_id}",
                        headers={"token": admin_token}, timeout=10)


@allure.feature("知识文章")
@allure.story("权限校验（越权）")
@allure.title("IF_ARTICLE_017 普通用户删除文章-应被拒绝")
@allure.severity(allure.severity_level.CRITICAL)
def test_article_delete_by_normal_user(user_token, admin_token):
    """管理员创建文章，普通用户尝试删除，应被拒绝"""
    create_resp = requests.post(
        BASE_URL + "/knowledge/article",
        headers={"token": admin_token},
        json={"title": "权限测试_删除", "categoryId": 1,
              "content": "测试内容", "summary": "测试摘要"},
        timeout=10,
    )
    data = create_resp.json()
    assert data["code"] == CODE_SUCCESS, f"管理员创建文章失败：{data}"
    article_id = data["data"]["id"]
    try:
        resp = requests.delete(BASE_URL + f"/knowledge/article/{article_id}",
                               headers={"token": user_token}, timeout=10)
        assert resp.status_code == 200, f"HTTP状态异常：{resp.status_code}"
        body = resp.json()
        assert body["code"] != CODE_SUCCESS, f"普通用户删除文章成功（越权）：{body}"
    finally:
        requests.delete(BASE_URL + f"/knowledge/article/{article_id}",
                        headers={"token": admin_token}, timeout=10)
