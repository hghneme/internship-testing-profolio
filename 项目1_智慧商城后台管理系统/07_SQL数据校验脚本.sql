-- 智慧商城后台管理系统 SQL 校验脚本
-- 说明：用于面试展示数据库校验思路，表名按常见电商系统命名。

-- 1. 校验订单实付金额是否等于商品金额 - 优惠金额 + 运费
SELECT order_no, goods_amount, discount_amount, freight_amount, pay_amount
FROM mall_order
WHERE pay_amount <> goods_amount - discount_amount + freight_amount;

-- 2. 校验已支付订单必须存在支付流水
SELECT o.order_no, o.status, o.pay_amount
FROM mall_order o
LEFT JOIN mall_payment p ON o.order_no = p.order_no AND p.pay_status = 'SUCCESS'
WHERE o.status IN ('PAID', 'SHIPPED', 'FINISHED') AND p.id IS NULL;

-- 3. 校验已发货订单必须有物流单号
SELECT order_no, status, carrier, tracking_no
FROM mall_order
WHERE status = 'SHIPPED' AND (tracking_no IS NULL OR tracking_no = '');

-- 4. 校验库存不能为负数
SELECT product_id, sku_id, available_stock, locked_stock
FROM mall_stock
WHERE available_stock < 0 OR locked_stock < 0;

-- 5. 校验优惠券已使用状态必须有核销订单
SELECT c.user_coupon_id, c.status, c.order_no
FROM mall_user_coupon c
LEFT JOIN mall_order o ON c.order_no = o.order_no
WHERE c.status = 'USED' AND o.id IS NULL;

-- 6. 今日成交金额口径：仅统计已支付且未全额退款订单
SELECT COALESCE(SUM(pay_amount - refunded_amount), 0) AS today_sales
FROM mall_order
WHERE pay_status = 'SUCCESS'
  AND created_at >= CURDATE()
  AND status NOT IN ('CANCELED', 'CLOSED');
