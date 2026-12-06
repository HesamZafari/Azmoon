# Playwright و TypeScript: نمونه‌های آمادهٔ کپی

```bash
npm install
npx playwright install
npm test
npm run test:headed
npm run report
# آدرس برنامه، نمونه:
PLAYWRIGHT_BASE_URL=http://localhost:3000 npm test
```

در ویندوز PowerShell برای env: `$env:PLAYWRIGHT_BASE_URL="http://localhost:3000"; npm test`.

```ts
import { test, expect } from '@playwright/test';

// رفتن به آدرس؛ baseURL از playwright.config.ts خوانده می‌شود.
await page.goto('/login');
// کلیک قابل دسترس
await page.getByRole('button', { name: 'ورود' }).click();
// ورود مقدار با label یا selector
await page.getByLabel('نام کاربری').fill('testuser');
await page.locator('#password').fill('change-me');
await page.getByLabel('رمز عبور').press('Enter');
// انتخاب گزینه، checkbox و radio
await page.getByLabel('کشور').selectOption({ label: 'ایران' });
await page.getByLabel('قوانین را می‌پذیرم').check();
await page.getByLabel('ارسال عادی').check();
// dropdown سفارشی: ابتدا باز کنید، سپس گزینهٔ accessible را برگزینید
await page.getByRole('combobox', { name: 'دسته‌بندی' }).click();
await page.getByRole('option', { name: 'کتاب' }).click();
// انتظار و بررسی بدون sleep ثابت
await expect(page.getByText('خوش آمدید')).toBeVisible();
await expect(page).toHaveURL(/dashboard/);
await expect(page).toHaveTitle(/فروشگاه/);
// locatorها
page.locator('.product-card');
page.getByText('افزودن به سبد', { exact: true });
page.getByTestId('cart-count');
// dialog
page.once('dialog', dialog => dialog.accept());
await page.getByRole('button', { name: 'حذف' }).click();
// iframe
const frame = page.frameLocator('#payment-frame');
await frame.getByLabel('شماره کارت').fill('4111111111111111');
// فایل
await page.getByLabel('انتخاب فایل').setInputFiles('fixtures/sample.png');
// تب جدید
const tabPromise = page.waitForEvent('popup');
await page.getByRole('link', { name: 'جزئیات' }).click();
const newPage = await tabPromise;
await expect(newPage).toHaveURL(/details/);
// تصویر برای عیب‌یابی
await page.screenshot({ path: 'artifacts/page.png', fullPage: true });
// APIRequestContext در تست UI برای آماده‌سازی/بررسی کمکی؛ contract را تطبیق دهید.
const response = await page.request.get('/api/products');
expect(response.ok()).toBeTruthy();
```

ترجیح با `getByRole`, `getByLabel` و test id پایدار است. از XPath شکننده و مکث‌های ثابت (`waitForTimeout`) دوری کنید؛ به‌جایش `expect(locator).toBeVisible()` و انتظار URL/متن به‌کار ببرید. مسیرها، متن‌ها و locatorهای بالا نمونه‌اند و نیاز به تطبیق با UI واقعی دارند. API flow نمونهٔ فعال ساخته نشده چون قرارداد endpointها نامعلوم است؛ آزمون‌های API در Postman هستند.
