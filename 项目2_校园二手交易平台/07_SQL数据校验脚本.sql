-- 校园二手交易平台 SQL 校验脚本

-- 1. 校验在售商品不能属于已封禁用户
SELECT i.id, i.title, i.status, u.status AS user_status
FROM campus_item i
JOIN campus_user u ON i.seller_id = u.id
WHERE i.status = 'ON_SALE' AND u.status = 'BANNED';

-- 2. 校验已取消订单对应商品应恢复在售
SELECT o.order_no, o.status AS order_status, i.status AS item_status
FROM campus_order o
JOIN campus_item i ON o.item_id = i.id
WHERE o.status = 'CANCELED' AND i.status <> 'ON_SALE';

-- 3. 校验已完成订单商品不能继续被下单
SELECT i.id, i.title, i.status, COUNT(o.id) AS finished_orders
FROM campus_item i
JOIN campus_order o ON i.id = o.item_id
WHERE o.status = 'FINISHED'
GROUP BY i.id, i.title, i.status
HAVING i.status <> 'SOLD';

-- 4. 校验举报下架后商品不可见
SELECT r.id AS report_id, i.id AS item_id, i.status, i.visible
FROM campus_report r
JOIN campus_item i ON r.item_id = i.id
WHERE r.handle_action = 'OFF_SHELF' AND (i.status <> 'OFF_SHELF' OR i.visible = 1);

-- 5. 校验收藏表不能重复收藏同一商品
SELECT user_id, item_id, COUNT(*) AS cnt
FROM campus_favorite
GROUP BY user_id, item_id
HAVING COUNT(*) > 1;
