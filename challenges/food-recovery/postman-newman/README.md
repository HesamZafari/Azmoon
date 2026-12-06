# حل قدم‌به‌قدم چالش Postman و Newman

هدف این بخش این است که روی **همان سفارش** ثابت کنید خطای پرداخت وضعیت و تاریخچه را تغییر نداده و تلاش مجدد فقط یک پرداخت موفق ثبت کرده است.

## ۱. راه‌اندازی و ساخت محیط

1. از ریشهٔ ریپو `node challenges/food-recovery/server.js` را اجرا کنید و ترمینال را باز نگه دارید.
2. در Postman، از **Environments → New** محیط `Food Recovery Local` را بسازید. `base_url` را `http://localhost:3001` بگذارید. `menu_id`، `order_id` و `history_before` در طول اجرا مقدار می‌گیرند. محیط را از انتخابگر بالای Postman فعال کنید.
3. از **Collections → New Collection** یک کالکشن بسازید. هر مرحله را با **Add request** اضافه و ذخیره کنید. URLها را با `{{base_url}}` وارد کنید. کد هر مرحله را در **Scripts → Post-response** همان درخواست قرار دهید. برای بدنه‌های JSON از **Body → raw → JSON** استفاده کنید.
4. هنگام ساخت، هر درخواست را یک‌بار به ترتیب Send کنید و تب **Test Results** را ببینید. پس از ساخت، کل کالکشن را از ابتدا اجرا کنید.

برای مقایسه بعد از حل، می‌توانید [کالکشن آماده](food-recovery.collection.json) و [Environment آماده](food-recovery.environment.json) را Import کنید.

## ۲. درخواست‌ها را به ترتیب بسازید

### 01 Menu

`GET {{base_url}}/menu` باید `200` بدهد.

```javascript
pm.test('HTTP 200', () => pm.response.to.have.status(200));

// Reset generated values so another run cannot supply stale IDs.
for (const key of ['menu_id', 'order_id', 'history_before']) {
  pm.environment.unset(key);
}
pm.test('Menu contains a numeric item ID', () => {
  const { menu } = pm.response.json();
  pm.expect(menu).to.be.an('array').that.is.not.empty;
  pm.expect(menu[0].id).to.be.a('number');
  pm.environment.set('menu_id', menu[0].id);
});
```

### 02 Create order

`POST {{base_url}}/order` باید `201` بدهد.

بدنه را وارد کنید. `{{$guid}}` باعث می‌شود کاربر هر بار جدید باشد، و شناسهٔ عددی غذا در JSON بدون کوتیشن می‌آید.

```json
{"user":"practice-{{$guid}}","items":[{{menu_id}}]}
```

```javascript
pm.test('HTTP 201', () => pm.response.to.have.status(201));

// Only save the ID after verifying the create response.
pm.test('Create returns an order ID', () => {
  pm.response.to.have.status(201);
  const { orderId } = pm.response.json();
  pm.expect(orderId).to.be.a('string').and.not.be.empty;
  pm.environment.set('order_id', orderId);
});
```

### 03 Initial state

`GET {{base_url}}/order/{{order_id}}/status` باید `200` بدهد.

```javascript
pm.test('HTTP 200', () => pm.response.to.have.status(200));

pm.test('Order starts pending with one history event', () => {
  pm.response.to.have.status(200);
  const { status, history } = pm.response.json();
  pm.expect(status).to.eql('pending');
  pm.expect(history).to.be.an('array').with.lengthOf(1);
  pm.expect(history[0].status).to.eql('pending');
  // Save the complete baseline, including timestamps.
  pm.environment.set('history_before', JSON.stringify(history));
});
```

### 04 Deliver too early

`POST {{base_url}}/order/{{order_id}}/deliver` باید `409` بدهد.

```javascript
pm.test('HTTP 409', () => pm.response.to.have.status(409));

pm.test('Delivery requires a paid order', () => {
  pm.expect(pm.response.json().message).to.eql('Invalid order state for this action');
});
```

### 05 Inject payment failure

`POST {{base_url}}/order/{{order_id}}/pay` باید `503` بدهد.

در **Headers** همین درخواست، `x-force-error: 503` را بگذارید. هدر را در سطح کالکشن یا روی Retry نگذارید.

```javascript
pm.test('HTTP 503', () => pm.response.to.have.status(503));

pm.test('The failure came from the requested injection', () => {
  pm.expect(pm.response.json().message).to.eql('Injected fault');
});
```

### 06 State after failure

`GET {{base_url}}/order/{{order_id}}/status` باید `200` بدهد.

```javascript
pm.test('HTTP 200', () => pm.response.to.have.status(200));

pm.test('Failed payment leaves status and full history unchanged', () => {
  const { status, history } = pm.response.json();
  pm.expect(status).to.eql('pending');
  pm.expect(history).to.deep.eql(JSON.parse(pm.environment.get('history_before')));
});
```

### 07 Retry payment

`POST {{base_url}}/order/{{order_id}}/pay` باید `200` بدهد.

```javascript
pm.test('HTTP 200', () => pm.response.to.have.status(200));

// The retry uses the original order ID and sends no fault header.
pm.test('Payment succeeds', () => {
  pm.expect(pm.response.json().message).to.eql('paid');
});
```

### 08 Verify recovery

`GET {{base_url}}/order/{{order_id}}/status` باید `200` بدهد.

```javascript
pm.test('HTTP 200', () => pm.response.to.have.status(200));

pm.test('Order is paid and history contains exactly one payment', () => {
  const { status, history } = pm.response.json();
  const baseline = JSON.parse(pm.environment.get('history_before'));
  pm.expect(status).to.eql('paid');
  pm.expect(history).to.have.lengthOf(baseline.length + 1);
  pm.expect(history.slice(0, baseline.length)).to.deep.eql(baseline);
  pm.expect(history.filter(event => event.status === 'paid')).to.have.lengthOf(1);
  pm.expect(history[history.length - 1].status).to.eql('paid');
});
```

### 09 Duplicate payment

`POST {{base_url}}/order/{{order_id}}/pay` باید `409` بدهد.

```javascript
pm.test('HTTP 409', () => pm.response.to.have.status(409));

pm.test('Duplicate payment is rejected', () => {
  pm.expect(pm.response.json().message).to.eql('Invalid order state for this action');
});
```

### 10 Verify no duplicate

`GET {{base_url}}/order/{{order_id}}/status` باید `200` بدهد.

```javascript
pm.test('HTTP 200', () => pm.response.to.have.status(200));

pm.test('Duplicate attempt did not change paid state or add an event', () => {
  const { status, history } = pm.response.json();
  pm.expect(status).to.eql('paid');
  pm.expect(history.map(event => event.status)).to.deep.eql(['pending', 'paid']);
});
```

### 11 Invalid menu item

`POST {{base_url}}/order` باید `400` بدهد.

بدنه را وارد کنید. `{{$guid}}` باعث می‌شود کاربر هر بار جدید باشد، و شناسهٔ عددی غذا در JSON بدون کوتیشن می‌آید.

```json
{"user":"invalid-{{$guid}}","items":[-1]}
```

```javascript
pm.test('HTTP 400', () => pm.response.to.have.status(400));

pm.test('Invalid item is rejected', () => {
  pm.expect(pm.response.json().message).to.eql('A user and valid menu item IDs are required');
});
```

## ۳. اجرای کامل و تحویل

1. در **Run collection**، محیط را انتخاب کنید، ترتیب مرحله‌های ۰۱ تا ۱۱ را بررسی کنید و **Iterations** را روی `1` بگذارید. پاسخ‌های `503`، `409` و `400` در مراحل تعیین‌شده مورد انتظارند. موفقیت هر مرحله با Assertionهای سبز مشخص می‌شود.
2. کالکشن را به صورت **Collection v2.1** و محیط را به JSON صادر کنید. اگر فایل‌های خودتان را صادر کردید، نام آن‌ها را در دستور جایگزین کنید. از پوشهٔ همین راهنما اجرا کنید:

   ```powershell
   npx newman run food-recovery.collection.json -e food-recovery.environment.json --bail --reporters cli,json --reporter-json-export newman-report.json
   $LASTEXITCODE
   ```

3. کد خروج `0` یعنی اجرا موفق بوده است. `--bail` بعد از اولین شکست Assertion اجرا را متوقف می‌کند تا مراحل وابسته پشت خطای اولیه پنهان نشوند. برای جمع‌آوری نتیجهٔ همهٔ مراحل می‌توانید آن را حذف کنید.
4. کالکشن، Environment و `newman-report.json` را تحویل دهید. در گزارش کوتاه بنویسید چه کدی تزریق شد، وضعیت قبل و بعد چه بود و چند رویداد `paid` ثبت شد. تعداد Assertionهای شکست‌خورده را از اجرای واقعی بردارید.

## ۴. عیب‌یابی

| نشانه | بررسی |
| --- | --- |
| `ECONNREFUSED` | سرور باید در حال اجرا باشد و `GET http://localhost:3001/menu` پاسخ بدهد. |
| پاسخ HTML | مسیر `/` رابط مرورگر است. برای API از `/menu` یا مسیر سفارش استفاده کنید. |
| `400` هنگام ایجاد سفارش | بدنه باید JSON معتبر باشد. بررسی کنید `menu_id` به عدد تبدیل شده و در کوتیشن نیست. |
| `404` روی مسیر وضعیت | محیط فعال، مقدار `order_id` و موفقیت مرحلهٔ ۰۲ را بررسی کنید. |
| Retry هم `503` می‌گیرد | هدر تزریق خطا فقط باید روی مرحلهٔ ۰۵ باشد. |
| Retry ناگهان `409` می‌گیرد | با GET وضعیت همان سفارش را بخوانید. اجرای دستی دوباره روی سفارش پرداخت‌شده عمداً `409` می‌دهد. برای اجرای دوباره از مرحلهٔ ۰۱ شروع کنید. |
