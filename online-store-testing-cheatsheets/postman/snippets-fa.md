# قطعه‌کدهای Postman به فارسی

در Postman، **Pre-request Script** پیش از ارسال درخواست اجرا می‌شود (ساخت داده/هدر/متغیر). **Post-response / Tests** پس از پاسخ اجرا می‌شود (assert، استخراج داده). در Newman نیز eventهای اسکریپت اجرا می‌شوند.

## بررسی پاسخ

```javascript
pm.test("HTTP 200", () => pm.response.to.have.status(200));
pm.test("JSON و Content-Type", () => {
  pm.expect(pm.response.headers.get("Content-Type") || "").to.include("application/json");
  pm.expect(() => pm.response.json()).not.to.throw();
});
pm.test("زمان پاسخ کمتر از حد", () => pm.expect(pm.response.responseTime).to.be.below(3000));
```

## استخراج داده، متغیرها و Bearer

```javascript
// پس از پاسخ Login: از هر دو قرارداد رایج پشتیبانی می‌کند.
const data = pm.response.json();
const token = data.access_token || data.token;
pm.expect(token, "توکن در پاسخ لازم است").to.be.a("string").and.not.empty;
pm.environment.set("access_token", token);
pm.collectionVariables.set("last_token", token);
pm.environment.set("product_id", data.products?.[0]?.id ?? data[0]?.id);
```

برای درخواست احرازشده: تب Authorization → **Bearer Token** → `{{access_token}}`. در Collection، مسیر Auth را به‌صورت Inherit auth from parent تنظیم کنید تا همهٔ درخواست‌ها یکسان شوند.

## Data-driven و nextRequest

```javascript
// Pre-request: نمونهٔ ساده برای iteration data (Runner/Newman).
const username = pm.iterationData.get("username");
if (username) pm.environment.set("username", username);
// Tests: هدایت جریان فقط وقتی ترتیب اجرا عمداً کنترل شده است.
if (pm.environment.get("run_next") === "true") postman.setNextRequest("Get products");
else postman.setNextRequest(null); // پایان جریان
```

برای اجرای پوشه، معمولاً ترتیب پوشه کافی است؛ `setNextRequest` می‌تواند جریان را از ترتیب عادی خارج کند. نام درخواست باید دقیق باشد. در Collection Runner/Newman از CSV/JSON iteration data استفاده کنید.

## آزمون خطا و نبود توکن

```javascript
const expected = (pm.environment.get("expected_error_statuses") || "400,401").split(",").map(Number);
pm.test("کد خطا در فهرست مستند است", () => pm.expect(expected).to.include(pm.response.code));
pm.test("بدنه خطا پیام قابل بررسی دارد", () => {
  const b = pm.response.json();
  pm.expect(Boolean(b.detail || b.error || b.message)).to.eql(true);
});
pm.test("توکن صادر نشده", () => {
  const b = pm.response.json();
  pm.expect(Boolean(b.access_token || b.token)).to.eql(false);
});
```

## نمونهٔ بدنه‌ها (مسیر و schema را تطبیق دهید)

Register/Login: `POST {{base_url}}{{register_path}}` یا `POST {{base_url}}{{login_path}}`؛ JSON:

```json
{"username":"{{username}}","password":"{{password}}"}
```

Cart: `POST {{base_url}}{{cart_path}}` با Bearer. اگر شناسه عددی است، مقدار بدون کوتیشن بسط می‌یابد:

```json
{"product_id": {{product_id}}, "quantity": 1}
```

اگر شناسه رشته‌ای است از `"product_id": "{{product_id}}"` استفاده کنید. Order: `POST {{base_url}}{{orders_path}}` (بدون بدنه فقط اگر API همین را می‌خواهد). Pay: `POST {{base_url}}{{orders_path}}/{{order_id}}{{pay_suffix}}`. Cancel: `POST {{base_url}}{{orders_path}}/{{cancelled_order_id}}{{cancel_suffix}}`. متد/مسیر/بدنهٔ این دو را از کاتالوگ واقعی بردارید.
