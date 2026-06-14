"""
校园二手交易平台 Playwright UI 自动化冒烟示例。
安装依赖后运行：pytest ui_playwright_smoke.spec.py
环境变量：
  CAMPUS_BASE_URL=http://campus-market.test.local
  CAMPUS_USER=13900000001
"""
import os
from pathlib import Path
from playwright.sync_api import expect, sync_playwright


BASE_URL = os.getenv("CAMPUS_BASE_URL", "http://campus-market.test.local")


def test_publish_search_favorite_smoke():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(f"{BASE_URL}/login")
        page.get_by_placeholder("请输入手机号").fill(os.getenv("CAMPUS_USER", "13900000001"))
        page.get_by_placeholder("请输入验证码").fill("888888")
        page.get_by_role("button", name="登录").click()
        expect(page.get_by_role("button", name="发布")).to_be_visible()

        page.get_by_role("button", name="发布").click()
        page.get_by_label("标题").fill("自动化测试二手显示器")
        page.get_by_label("价格").fill("399")
        page.get_by_label("描述").fill("仅用于测试环境的商品数据")
        page.get_by_label("校区").select_option("南校区")
        fixture = Path(__file__).with_name("fixture_item.png")
        if fixture.exists():
            page.get_by_label("商品图片").set_input_files(str(fixture))
        page.get_by_role("button", name="提交发布").click()
        expect(page.get_by_text("发布成功")).to_be_visible()

        page.goto(BASE_URL)
        page.get_by_placeholder("搜索校园闲置").fill("显示器")
        page.keyboard.press("Enter")
        expect(page.get_by_text("自动化测试二手显示器")).to_be_visible()
        page.get_by_text("自动化测试二手显示器").click()
        page.get_by_role("button", name="收藏").click()
        expect(page.get_by_role("button", name="已收藏")).to_be_visible()
        browser.close()
