# حل چالش JMeter

## ۱. آماده‌سازی

1. از ریشهٔ ریپو `node challenges/food-recovery/server.js` را اجرا کنید. در مرورگر `http://localhost:3001/menu` را باز کنید و وجود منو را ببینید.
2. JMeter را از `bin/jmeter.bat` باز کنید. سه برنامهٔ [Recovery](recovery.jmx)، [Load](load.jmx) و [Soak](soak.jmx) مستقل‌اند. برای ساخت دستی مراحل زیر را دنبال کنید و فایل‌های آماده را برای مقایسه باز کنید.
3. زیر **Test Plan → Add → Config Element → HTTP Request Defaults**، پورت `3001`، میزبان `localhost` و Protocol برابر `http` بگذارید. در تب **Advanced**، Connect Timeout را `1000` تنظیم کنید.

## ۲. بازیابی بعد از Timeout

1. **Add → Threads (Users) → Thread Group** را بزنید. Threads و Loop Count را `1` و رفتار خطا را **Continue** بگذارید. در HTTP Request Defaults مقدار Response Timeout برابر `1000 ms` باشد.
2. زیر Thread Group سه **Sampler → HTTP Request** با Method برابر GET و Path برابر `/menu` بسازید.
3. زیر درخواست دوم **Config Element → HTTP Header Manager** اضافه کنید و `x-delay-ms: 3000` بگذارید. تنها همین درخواست باید تأخیر بگیرد.
4. روی درخواست اول و سوم **Assertions → Response Assertion** بگذارید. **Response Code → Equals → 200** را تنظیم کنید. برنامهٔ آماده علاوه بر کد، وجود آرایهٔ منوی غیرخالی را بررسی می‌کند.
5. زیر درخواست دوم **Assertions → JSR223 Assertion** با Language برابر Groovy اضافه کنید. اسکریپت کامنت‌دار را از **Assert expected read timeout** در برنامهٔ آمادهٔ Recovery کپی کنید. این بررسی فقط Timeout خواندن را به‌عنوان نتیجهٔ مورد انتظار موفق ثبت می‌کند. پاسخ HTTP 200 یا خطای اتصال در این مرحله شکست است.
6. برای بررسی اولیه **Listener → View Results Tree** را اضافه کنید. در اجرای دستی، نمونه‌ها باید به ترتیب `200 → SocketTimeoutException → 200` باشند. مدت مرحلهٔ دوم باید نزدیک مهلت خواندن باشد. قبل از اجرای CLI Listener را غیرفعال کنید.

## ۳. بار و پایداری زمانی

1. در برنامه‌ای جدا، Thread Group با **۱۰ کاربر**، **Ramp-up برابر ۱۰ ثانیه**، **Loop Count → Infinite** و **Specify Thread lifetime** بسازید. **Duration** را برای Load روی `60` ثانیه بگذارید.
2. فقط یک GET برای `/menu` قرار دهید. Response Timeout را `2000 ms` بگذارید. زیر گروه **Timer → Constant Timer** با مکث `500 ms` قرار دهید تا کاربران بدون مکث به سرور درخواست نزنند.
3. زیر درخواست کد `200` و منوی غیرخالی را بررسی کنید. در فایل آماده، **JSR223 Assertion** پاسخ را با `JsonSlurper` می‌خواند و شرط آرایهٔ غیرخالی را بررسی می‌کند.
4. برای Soak همین بار و مکث را نگه دارید و Duration را `300` ثانیه کنید. دو بازهٔ هم‌اندازه بعد از Ramp-up، مانند ثانیهٔ ۳۰ تا ۹۰ و ۲۳۰ تا ۲۹۰، را مقایسه کنید. معیار تمرینی Load، خطای کمتر از ۱٪ و p95 حداکثر ۸۰۰ میلی‌ثانیه است. نتیجه را از دادهٔ اجرا بنویسید.

## ۴. اجرای CLI و تحویل

از همین پوشه در PowerShell اجرا کنید. دستورها فرض می‌کنند `jmeter.bat` در PATH است.

```powershell
jmeter.bat -n -t recovery.jmx -l recovery-01.jtl -e -o recovery-report-01
jmeter.bat -n -t load.jmx -l load-01.jtl -e -o load-report-01
jmeter.bat -n -t soak.jmx -l soak-01.jtl -e -o soak-report-01
```

برای تکرار از نام JTL جدید و پوشهٔ خروجی خالی یا جدید استفاده کنید. در Load و Soak می‌توانید `-Jusers=10 -Jramp=10 -Jduration=60` را متناسب با اجرا تغییر دهید. برای آدرس دیگر از `-Jhost` و `-Jport` استفاده کنید.

در `index.html` گزارش، **Statistics** را برای p95، Error % و Throughput ببینید. نمودارهای زمانی را برای مقایسهٔ بازه‌های Soak استفاده کنید. برای p95 هر بازه، نمونه‌های همان بازه را از JTL جدا کنید و p95 را از زمان‌های elapsed همان نمونه‌ها به دست آورید. فایل JMX، JTL و گزارش HTML هر اجرا را تحویل دهید و در `Report.md` بار، معیار و عدد واقعی مشاهده‌شده را ثبت کنید.
