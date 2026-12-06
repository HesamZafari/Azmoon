# بستهٔ برگه‌های تقلب آزمون فروشگاه آنلاین

> **هشدار قرارداد API:** مسیرهای دقیق، متدها، بدنه‌ها، نام فیلدها و مقادیر وضعیت در این نمونه قطعی نیستند. پیش از اجرا، همهٔ گزینه‌ها را با **کاتالوگ API واقعی یا mock server مورد استفاده** تطبیق دهید. این بسته فقط الگو و ابزار آماده می‌کند؛ هیچ‌یک از آزمون‌ها روی API واقعی/ماک اجرا نشده‌اند و نتیجه‌ای گزارش نمی‌شود.

## نقشهٔ سناریوها

1. **راه‌اندازی یک‌باره:** `Register` کاربر آزمایشی (پیش‌فرض `testuser` / `change-me`). اگر کاربر از قبل وجود دارد، ثبت‌نام را رد کنید و با حساب موجود ادامه دهید؛ برای محیط واقعی رمز یا اطلاعات حساس وارد مخزن نکنید.
2. **Happy path E2E:** Login ← Get products ← Add to cart ← Create order ← Pay ← Verify order status. شناسه محصول، توکن و شناسه سفارش از پاسخ‌های قبلی استخراج می‌شوند.
3. **Negative checks:** ورود نامعتبر، فهرست محصولات بدون احراز هویت، افزودن محصول نامعتبر. کد خطا و وجود متن خطا بررسی می‌شود.
4. **مسیر جایگزین لغو:** Login ← Get products ← Add to cart ← ایجاد سفارش مستقل ← لغو ← تلاش پرداختِ مورد انتظار برای رد ← بازخوانی و اطمینان از باقی‌ماندن وضعیت لغوشده.

## ترتیب اجرای دقیق

1. سرویس/API یا mock server را خودتان اجرا کنید و در Postman، `Local Environment` را انتخاب کنید.
2. مقادیر Environment را با مستندات تطبیق دهید (به‌ویژه مسیرها، پسوند پرداخت/لغو/وضعیت، کدهای HTTP و وضعیت‌ها).
3. در صورت نیاز فقط یک بار `00 - One-time setup / Register` را اجرا کنید. در غیر این صورت مستقیم به مرحله بعد بروید.
4. پوشهٔ `01 - Happy path E2E` را به ترتیب نمایش داده‌شده با Collection Runner یا Newman اجرا کنید؛ برای وضعیت پاک، سبد خرید/دادهٔ تازه داشته باشید.
5. پوشهٔ `02 - Negative checks` را اجرا کنید؛ اگر سرویس از کدهای متفاوت مستندشده استفاده می‌کند، مقادیر متغیرهای خطا را تغییر دهید.
6. پوشهٔ `03 - Alternative path - cancel` را به ترتیب اجرا کنید؛ سفارش جداگانه برای لغو می‌سازد.
7. پس از اجرا، گزارش را با نتایج واقعی خودتان در `reports/Report-template-fa.md` تکمیل کنید. نمونهٔ گزارش، نتیجهٔ ساختگی ندارد.

**نکتهٔ Flow Runner:** ترتیب درخواست‌ها مهم است؛ درخواست‌ها باید داخل پوشه و به همان ترتیب اجرا شوند. وضعیت‌های قبلی یا اجرای مجدد ممکن است به‌علت وجود کاربر/سبد خرید/سفارش تکراری اثر بگذارد.

## اختلاف‌های موجود در نمونه و راه تطبیق

- ورود در بخش‌های مختلف هم `POST /login` و هم `POST /users/login` است. Environment پیش‌فرض `/users/login` دارد؛ در صورت انطباق کاتالوگ، `login_path` را `/login` کنید.
- پاسخ Login در متن هم `token` و هم `access_token` دارد. استخراج‌کننده هر دو را می‌پذیرد و در `access_token` و `auth_token` ذخیره می‌کند.
- پاسخ محصولات گاهی آرایهٔ مستقیم و گاهی `{ "products": [...] }` فرض شده است. استخراج‌کننده هر دو شکل را می‌پذیرد.
- شناسهٔ سفارش در نمونه هم `id` و هم `order_id` است؛ هر دو پشتیبانی می‌شوند.
- وضعیت‌ها در نمونه با حروف بزرگ/کوچک متفاوت‌اند. تطبیق وضعیت بدون حساسیت به بزرگی حروف انجام می‌شود؛ `paid_statuses` و `cancelled_status` را مطابق قرارداد تنظیم کنید.
- مسیر لغو در نمونه قطعی نیست. این کالکشن به‌طور پیش‌فرض `POST /orders/{id}/cancel` می‌سازد (`cancel_suffix=/cancel`). روش/مسیر را با کاتالوگ بررسی و در صورت نیاز درخواست را ویرایش کنید.
- در متن قدیمی مسیر وضعیت از غلط املایی `{{order-id}}` استفاده شده؛ متغیر درست کالکشن `{{order_id}}` است.
- مسیر پرداخت پیش‌فرض `POST /orders/{id}/pay` و مسیر وضعیت `GET /orders/{id}` است؛ هیچ‌یک را بدون تطبیق با مستندات قطعی فرض نکنید.

## پیش‌نیازها و راه‌اندازی Postman/Newman

- Postman Desktop/Web، API یا mock server محلی در دسترس، و Environment واردشده.
- Postman: **Import** هر دو فایل `postman/Online-Store-API-Tests.postman_collection.json` و `postman/Local-Environment.postman_environment.json`؛ سپس Environment را انتخاب و متغیرها را مرور کنید.
- Newman اختیاری (Node.js/npm لازم):

```bash
npm install --global newman
newman run postman/Online-Store-API-Tests.postman_collection.json \
  -e postman/Local-Environment.postman_environment.json
```

آزمون‌های API در **Postman/Newman** هستند؛ این‌ها آزمون رابط کاربری مرورگر نیستند. برای نمونه‌های کپی‌پذیر، `postman/snippets-fa.md` را ببینید.

## Playwright

Playwright در این بسته برای **آزمون UI مرورگر** است، نه جایگزین مجموعهٔ API در Postman. قالب UI عمداً با `test.describe.skip` غیرفعال است تا بدون دانستن URL و selectorها وانمود به اجراپذیری نکند. همهٔ نقاط سفارشی‌سازی با TODO علامت‌گذاری شده‌اند.

```bash
cd playwright
npm install
npx playwright install
# پس از تکمیل TODOهای URL و locatorها:
npm test
npm run test:headed
npm run report
```

تنظیم `PLAYWRIGHT_BASE_URL` آدرس اپلیکیشن را تعیین می‌کند؛ مقدار پیش‌فرض `http://localhost:3000` فقط نمونه است. راهنمای snippets در `playwright/snippets-fa.md` است.

## فایل‌ها

- `postman/Online-Store-API-Tests.postman_collection.json` — Collection v2.1 با چهار پوشهٔ مرتب.
- `postman/Local-Environment.postman_environment.json` — مقادیر پیش‌فرض و متغیرهای قابل تنظیم.
- `postman/snippets-fa.md` — قطعه‌کدها و نمونهٔ درخواست‌ها.
- `playwright/` — تنظیمات، بسته و قالب UI غیرفعال تا زمان تطبیق.
- `reports/Report-template-fa.md` — گزارش خالی برای تکمیل پس از آزمون واقعی.
