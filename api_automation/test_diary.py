# 情绪日记接口自动化测试
import allure
import pytest
import requests
from config import BASE_URL, CODE_SUCCESS


@allure.feature("情绪日记")
@allure.story("新增日记")
@allure.title("IF_DIARY_001 正常提交日记")
@allure.severity(allure.severity_level.NORMAL)
def test_diary_create(user_token):
    """正常提交日记"""
    resp = requests.post(
        BASE_URL + "/emotion-diary",
        headers={"token": user_token},
        json={
            "diaryDate": "2026-09-20",
            "moodScore": 5,
            "dominantEmotion": "开心",
            "emotionTriggers": "工作压力",
            "diaryContent": "今天有点累",
            "sleepQuality": 4,
            "stressLevel": 2,
        },
        timeout=10,
    )
    assert resp.status_code == 200, f"HTTP状态异常：{resp.status_code}"
    data = resp.json()
    assert data["code"] == CODE_SUCCESS, f"提交日记失败：{data}"

@pytest.mark.xfail(reason="已知缺陷 BUG-004：缺评分可提交", strict=True)
@allure.feature("情绪日记")
@allure.story("新增日记")
@allure.title("IF_DIARY_002 缺 moodScore 提交（BUG-004）")
@allure.severity(allure.severity_level.NORMAL)
@allure.description("已知缺陷：后端未校验 moodScore 必填，缺字段仍可提交成功，本用例持续红，用于缺陷回归")
def test_diary_create_empty_moodScore(user_token):
    """提交日记失败：moodScore为空（不传字段）"""
    resp = requests.post(
        BASE_URL + "/emotion-diary",
        headers={"token": user_token},
        json={
            "diaryDate": "2026-09-20",
            "dominantEmotion": "开心",
            "emotionTriggers": "工作压力",
            "diaryContent": "今天有点累",
            "sleepQuality": 4,
            "stressLevel": 2,
        },
        timeout=10,
    )
    assert resp.status_code == 200, f"HTTP状态异常：{resp.status_code}"
    data = resp.json()
    assert data["code"] != CODE_SUCCESS, f"moodScore为空，但是日记提交成功：{data}"

@pytest.mark.xfail(reason="已知缺陷 BUG-004：缺情绪可提交", strict=True)
@allure.feature("情绪日记")
@allure.story("新增日记")
@allure.title("IF_DIARY_003 缺 dominantEmotion 提交（BUG-004）")
@allure.severity(allure.severity_level.NORMAL)
@allure.description("已知缺陷：后端未校验 dominantEmotion 必填，缺字段仍可提交成功，本用例持续红，用于缺陷回归")
def test_diary_create_empty_dominantEmotion(user_token):
    """提交日记失败：dominantEmotion为空（不传字段）"""
    resp = requests.post(
        BASE_URL + "/emotion-diary",
        headers={"token": user_token},
        json={
            "diaryDate": "2026-09-20",
            "moodScore": 5,
            "emotionTriggers": "工作压力",
            "diaryContent": "今天有点累",
            "sleepQuality": 4,
            "stressLevel": 2,
        },
        timeout=10,
    )
    assert resp.status_code == 200, f"HTTP状态异常：{resp.status_code}"
    data = resp.json()
    assert data["code"] != CODE_SUCCESS, f"dominantEmotion为空，但是日记提交成功：{data}"


@allure.feature("情绪日记")
@allure.story("后台分页")
@allure.title("IF_DIARY_004 日记分页查询")
@allure.severity(allure.severity_level.NORMAL)
def test_diary_page(admin_token):
    """获取日记分页列表"""
    resp = requests.get(
        BASE_URL + "/emotion-diary/admin/page",
        headers={"token": admin_token},
        params={"pageNum": 1, "pageSize": 10},
        timeout=10,
    )
    assert resp.status_code == 200, f"HTTP状态异常：{resp.status_code}"
    data = resp.json()
    assert data["code"] == CODE_SUCCESS, f"获取日记分页列表失败：{data}"


@allure.feature("情绪日记")
@allure.story("后台分页")
@allure.title("IF_DIARY_005 无 Token 分页-应被拦截")
@allure.severity(allure.severity_level.CRITICAL)
def test_diary_page_emptyToken():
    """无Token获取日记分页列表"""
    resp = requests.get(
        BASE_URL + "/emotion-diary/admin/page",
        headers={},
        params={"pageNum": 1, "pageSize": 10},
        timeout=10,
    )
    assert resp.status_code == 403, f"无 token 应返回 403，实际：{resp.status_code}"


@allure.feature("情绪日记")
@allure.story("后台删除")
@allure.title("IF_DIARY_006 删除存在的日记")
@allure.severity(allure.severity_level.NORMAL)
def test_diary_delete_id(user_token, admin_token):
    """删除存在id的日记"""
    with allure.step("1. 先创建一条日记，获取 id"):
        create_resp = requests.post(
            BASE_URL + "/emotion-diary",
            headers={"token": user_token},
            json={
                "diaryDate": "2026-09-20",
                "moodScore": 5,
                "dominantEmotion": "开心",
                "emotionTriggers": "工作压力",
                "diaryContent": "今天有点累",
                "sleepQuality": 4,
                "stressLevel": 2,
            },
            timeout=10,
        )
        assert create_resp.status_code == 200, f"HTTP状态异常：{create_resp.status_code}"
        data = create_resp.json()
        assert data["code"] == CODE_SUCCESS, f"提交日记失败：{data}"
        diary_id = data["data"]["id"]

    with allure.step("2. 删除该日记，断言删除成功"):
        resp = requests.delete(
            BASE_URL + f"/emotion-diary/admin/{diary_id}",
            headers={"token": admin_token},
            timeout=10,
        )
        assert resp.status_code == 200, f"HTTP状态异常：{resp.status_code}"
        del_data = resp.json()
        assert del_data["code"] == CODE_SUCCESS, f"在存在id的情况下，日记删除失败：{del_data}"


@allure.feature("情绪日记")
@allure.story("后台删除")
@allure.title("IF_DIARY_007 删除不存在的日记")
@allure.severity(allure.severity_level.NORMAL)
def test_diary_delete_id_emptyId(admin_token):
    """删除不存在id的日记"""
    not_exist_id = "10000000000000000000000000000000"
    resp = requests.delete(
        BASE_URL + f"/emotion-diary/admin/{not_exist_id}",
        headers={"token": admin_token},
        timeout=10,
    )
    assert resp.status_code == 200, f"HTTP状态异常：{resp.status_code}"
    data = resp.json()
    assert data["code"] != CODE_SUCCESS, f"在不存在id的情况下，日记删除成功：{data}"


# ---------- 权限校验（普通用户越权）- 已知缺陷 BUG-011 ----------

@allure.feature("情绪日记")
@allure.story("权限校验（越权）")
@allure.title("IF_DIARY_008 普通用户查看日记后台分页-应被拒绝（BUG-011）")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.xfail(reason="已知缺陷 BUG-011：日记后台分页未校验角色", strict=True)
def test_diary_admin_page_by_normal_user(user_token):
    """普通用户调后台分页接口，应被拒绝"""
    resp = requests.get(
        BASE_URL + "/emotion-diary/admin/page",
        headers={"token": user_token},
        params={"pageNum": 1, "pageSize": 1},
        timeout=10,
    )
    if resp.status_code == 200:
        data = resp.json()
        assert data["code"] != CODE_SUCCESS, f"普通用户能看到后台日记分页：{data}"
    else:
        assert resp.status_code in (401, 403), f"异常状态码：{resp.status_code}"


@allure.feature("情绪日记")
@allure.story("权限校验（越权）")
@allure.title("IF_DIARY_009 普通用户删除后台日记-应被拒绝（BUG-011）")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.xfail(reason="已知缺陷 BUG-011：日记后台删除未校验角色", strict=True)
def test_diary_admin_delete_by_normal_user(user_token, admin_token):
    """普通用户创建日记后，尝试用后台删除接口删除，应被拒绝"""
    create_resp = requests.post(
        BASE_URL + "/emotion-diary",
        headers={"token": user_token},
        json={"diaryDate": "2026-12-10", "moodScore": 5, "dominantEmotion": "开心",
              "emotionTriggers": "权限测试", "diaryContent": "权限测试",
              "sleepQuality": 4, "stressLevel": 2},
        timeout=10,
    )
    data = create_resp.json()
    assert data["code"] == CODE_SUCCESS, f"创建日记失败：{data}"
    diary_id = data["data"]["id"]
    try:
        resp = requests.delete(
            BASE_URL + f"/emotion-diary/admin/{diary_id}",
            headers={"token": user_token},
            timeout=10,
        )
        if resp.status_code == 200:
            body = resp.json()
            assert body["code"] != CODE_SUCCESS, f"普通用户删除后台日记成功（越权）：{body}"
        else:
            assert resp.status_code in (401, 403), f"异常状态码：{resp.status_code}"
    finally:
        requests.delete(BASE_URL + f"/emotion-diary/admin/{diary_id}",
                        headers={"token": admin_token}, timeout=10)
