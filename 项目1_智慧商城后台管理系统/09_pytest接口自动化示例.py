"""
智慧商城后台管理系统 pytest 接口自动化示例。
运行前设置环境变量：
  MALL_BASE_URL=http://mall-admin.test.local
  MALL_USER=13800000001
  MALL_PASSWORD=Aa123456
"""
import os
import requests


BASE_URL = os.getenv("MALL_BASE_URL", "http://mall-admin.test.local")


def test_admin_login_success():
    payload = {
        "mobile": os.getenv("MALL_USER", "13800000001"),
        "password": os.getenv("MALL_PASSWORD", "Aa123456"),
        "captcha": "8888",
    }
    resp = requests.post(f"{BASE_URL}/api/admin/login", json=payload, timeout=10)
    assert resp.status_code == 200
    data = resp.json()
    assert data["code"] == 0
    assert data["data"]["token"]


def test_create_product_price_boundary():
    payload = {"name": "边界值测试商品", "price": 0, "stock": 10}
    resp = requests.post(f"{BASE_URL}/api/admin/products", json=payload, timeout=10)
    assert resp.status_code in (200, 400)
    data = resp.json()
    assert data["code"] != 0
    assert "价格" in data.get("message", "")


def test_order_list_contract():
    resp = requests.get(f"{BASE_URL}/api/admin/orders", params={"page": 1, "page_size": 20}, timeout=10)
    assert resp.status_code == 200
    data = resp.json()
    assert "code" in data
    assert "data" in data
    assert isinstance(data["data"].get("list", []), list)
