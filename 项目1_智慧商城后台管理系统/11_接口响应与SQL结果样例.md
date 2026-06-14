# 智慧商城后台管理系统接口响应与 SQL 结果样例

## 1. 登录接口成功响应

```json
{
  "code": 0,
  "message": "success",
  "data": {
    "token": "mock-admin-token-20260614",
    "user_id": 10001,
    "role": "ADMIN",
    "menus": ["dashboard", "product", "order", "coupon"]
  }
}
```

校验点：HTTP 状态码为 200；业务码为 0；token 非空；菜单包含当前角色允许访问的模块。

## 2. 商品价格非法响应

```json
{
  "code": 400102,
  "message": "商品价格必须大于 0",
  "data": null
}
```

校验点：非法价格不能落库；前端提示要能让运营人员看懂。

## 3. 重复发货缺陷响应

```json
{
  "code": 0,
  "message": "success",
  "data": {
    "order_no": "SO202606140001",
    "status": "SHIPPED",
    "tracking_no": "SF1234567891"
  }
}
```

问题：订单已经是 `SHIPPED` 状态时仍返回成功，导致物流单号被覆盖。

修复预期：

```json
{
  "code": 409001,
  "message": "订单已发货，不能重复发货",
  "data": null
}
```

## 4. SQL 校验结果样例

### 已支付订单缺少支付流水

```text
order_no        status   pay_amount
SO202606140018  PAID     129.00
```

判断：订单状态已支付，但 `mall_payment` 没有成功流水，属于数据一致性问题。

### 今日成交金额统计口径

```text
today_sales
1688.50
```

判断：应排除已取消、已关闭订单，并扣除已退款金额。
