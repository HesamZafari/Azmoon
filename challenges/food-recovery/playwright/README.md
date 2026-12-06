# حل قدم‌به‌قدم چالش Playwright UI

## ۱. محیط را آماده کنید

از ریشهٔ ریپو `node challenges/food-recovery/server.js` را اجرا کنید. در ترمینال دوم وارد پوشهٔ همین راهنما شوید:

```powershell
npm install
npx playwright install chromium
npm run test:headed
```

آدرس پیش‌فرض فرانت‌اند `http://localhost:3001` است. برای آدرس دیگر، پیش از اجرا `$env:UI_BASE_URL` را تنظیم کنید.

## ۲. مسیر موفق را بنویسید

1. در یک فایل `*.spec.js` از `@playwright/test`، `test` و `expect` را وارد کنید. در تابع تست، fixture به نام `page` را بگیرید.
2. با `page.goto('/')` صفحه را باز کنید. اولین `menu-item` را پیدا کنید و از `toBeVisible()` استفاده کنید.
3. روی `add-item` داخل همان آیتم و بعد `submit-order` کلیک کنید. از `expect(page.getByTestId('order-status')).toHaveText('pending')` استفاده کنید.
4. روی `pay-order` کلیک کنید و منتظر وضعیت `paid` بمانید. Assertion خود Playwright برای تغییر UI منتظر می‌ماند.

## ۳. خطا و تلاش دوباره را پوشش دهید

1. در تستی جدا سفارش تازه بسازید و `pending` را بررسی کنید.
2. پیش از کلیک روی پرداخت، با `page.route` درخواست `POST /order/{id}/pay` را کنترل کنید و با `route.fulfill` پاسخ JSON با کد `503` بدهید.
3. پرداخت را بزنید. باید `payment-error` قابل مشاهده و `order-status` همچنان `pending` باشد.
4. با `page.unroute` همان handler را بردارید. دوباره روی دکمه کلیک کنید و وضعیت `paid` و پنهان شدن پیام خطا را بررسی کنید.

کد کامل و کامنت‌دار در [تست سفارش](tests/order-ui.spec.js) است.

## ۴. منوی خالی یا ناموفق را پوشش دهید

در تست مستقل، قبل از باز کردن صفحه `GET /menu` را کنترل کنید. برای حالت خالی `{ menu: [] }` بدهید و `menu-empty` را بررسی کنید. برای حالت خطا پاسخ `503` بدهید و `menu-error` را بررسی کنید. در هر دو حالت تعداد آیتم‌ها باید صفر باشد. [نمونهٔ پارامتری منو](tests/menu-ui.spec.js)

## ۵. اجرا و تحویل

```powershell
npm test
npx playwright test tests/order-ui.spec.js --debug
npm run report
```

در صورت شکست، Trace همان تست را در HTML Report باز کنید. اگر `pending` ظاهر نمی‌شود، پاسخ ثبت سفارش را بررسی کنید. اگر پیام خطا ظاهر نمی‌شود، Method و مسیر واقعی پرداخت را با handler تطبیق دهید و بررسی کنید handler قبل از کلیک نصب شده باشد. کانفیگ، تست‌ها و پوشهٔ گزارش HTML را تحویل دهید. در `Report.md` مشاهده و انتظار هر مورد ناموفق را ثبت کنید.
