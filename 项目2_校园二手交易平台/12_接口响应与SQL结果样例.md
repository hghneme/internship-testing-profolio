# 校园二手交易平台接口响应与 SQL 结果样例

## 1. 商品发布成功响应

```json
{
  "code": 0,
  "message": "success",
  "data": {
    "item_id": 10001,
    "title": "自动化测试二手显示器",
    "status": "ON_SALE",
    "price": 399,
    "campus": "南校区"
  }
}
```

校验点：商品 ID 非空；状态为在售；价格和校区与请求一致。

## 2. 搜索筛选响应

```json
{
  "code": 0,
  "message": "success",
  "data": {
    "total": 1,
    "list": [
      {
        "item_id": 10001,
        "title": "自动化测试二手显示器",
        "price": 399,
        "campus": "南校区"
      }
    ]
  }
}
```

校验点：关键词命中标题或描述；价格在筛选区间；翻页时筛选参数不能丢。

## 3. 取消订单后仍可操作缺陷

```json
{
  "code": 409002,
  "message": "订单已取消，不能继续确认交易",
  "data": null
}
```

前端问题：取消订单后按钮没有刷新，仍展示“确认交易”。虽然接口拦截了，但用户体验和状态展示错误。

## 4. SQL 校验结果样例

### 取消订单后商品未恢复在售

```text
order_no        order_status  item_status
CM202606140009  CANCELED      LOCKED
```

判断：订单取消后商品仍处于锁定状态，其他买家无法下单。

### 重复收藏数据

```text
user_id  item_id  cnt
20001    10001    2
```

判断：收藏接口缺少唯一约束或幂等处理。
