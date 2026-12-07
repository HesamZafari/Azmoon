# آزمایشگاه تمرین با GapGPT

سؤال تمرینی را در [question.md](question/question.md) بنویس. فرمان ترمینال متن همان فایل را به GapGPT می‌فرستد و پاسخ Markdown را با نام زمان‌دار در پوشهٔ [answer](answer/) ذخیره می‌کند.

## راه‌اندازی در PowerShell

از [پنل GapGPT](https://gapgpt.ir/) نشانی پایهٔ سازگار با Responses API، شناسهٔ مدل و کلید API را بردار. در PowerShell 7، از ریشهٔ ریپازیتوری اجرا کن:

```powershell
$env:GAPGPT_BASE_URL = Read-Host "API base URL"
$env:GAPGPT_MODEL = Read-Host "Model ID"
$env:GAPGPT_API_KEY = Read-Host -MaskInput "GapGPT API key"
```

نشانی پایه را بدون پسوند `/responses` وارد کن. کلید را در فایل‌های ریپازیتوری ذخیره نکن.

## ارسال سؤال

یک بار کتابخانهٔ Python را نصب کن. برنامه با همین کتابخانه به API گپ‌جی‌پی‌تی درخواست می‌فرستد.

```powershell
python -m pip install -r .\practice-studio\requirements.txt
```

پس از ذخیرهٔ سؤال، در همان ترمینال اجرا کن:

```powershell
python .\practice-studio\ask.py
```

هر اجرای موفق مسیر یک فایل جدید را چاپ می‌کند. فایل‌های قبلی بازنویسی نمی‌شوند.

