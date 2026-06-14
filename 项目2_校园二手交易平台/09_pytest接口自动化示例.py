"""
校园二手交易平台 pytest 接口自动化示例。
运行前设置：
  CAMPUS_BASE_URL=http://campus-market.test.local
"""
import os
import requests


BASE_URL = os.getenv("CAMPUS_BASE_URL", "http://campus-market.test.local")


def test_sms_login_contract():
    resp = requests.post(
        f"{BASE_URL}/api/auth/sms-login",
        json={"mobile": "13900000001", "code": "888888"},
        timeout=10,
    )
    assert resp.status_code == 200
    data = resp.json()
    assert data["code"] == 0
    assert data["data"]["token"]


def test_search_price_filter_contract():
    resp = requests.get(
        f"{BASE_URL}/api/items/search",
        params={"keyword": "显示器", "min_price": 100, "max_price": 500, "page": 1},
        timeout=10,
    )
    assert resp.status_code == 200
    data = resp.json()
    assert data["code"] == 0
    for item in data["data"].get("list", []):
        assert 100 <= item["price"] <= 500


def test_create_order_requires_item_id():
    resp = requests.post(f"{BASE_URL}/api/orders", json={"meet_place": "图书馆门口"}, timeout=10)
    assert resp.status_code in (200, 400)
    data = resp.json()
    assert data["code"] != 0
    assert "商品" in data.get("message", "")
