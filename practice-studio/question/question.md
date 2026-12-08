حتماً؛ این نسخه سطح متوسط است و روی مفاهیم اصلی JMeter تمرکز دارد: CSV، احراز هویت، استخراج توکن، ارسال درخواست وابسته و بررسی پاسخ.

چالش JMeter: تست عملکرد ورود و ثبت سفارش
سناریو
یک فروشگاه آنلاین می‌خواهد بررسی کند که با افزایش کاربران، کاربران بتوانند وارد شوند و سفارش ثبت کنند.

مسیر هر کاربر
ورود به سامانهPOST /api/login
استخراج توکن دسترسی از پاسخ
دریافت فهرست محصولاتGET /api/products
ثبت سفارش با یکی از محصولاتPOST /api/orders
بررسی کد پاسخ و وجود شناسه سفارش
داده‌های ورودی
یک فایل users.csv داشته باش:

csv
username,password,productId
user1,password1,101
user2,password2,102
user3,password3,103
در JMeter از CSV Data Set Config برای خواندن اطلاعات استفاده کن.

تنظیم بار
تعداد کاربران: ۵۰
Ramp-up: ۶۰ ثانیه
تعداد تکرار هر کاربر: ۵ بار
در صورت نیاز، زمان تست را حدود ۵ دقیقه نگه دار.
اجزای پیشنهادی Test Plan
text
Test Plan
└── Thread Group
    ├── CSV Data Set Config
    ├── HTTP Request Defaults
    ├── HTTP Header Manager
    ├── Once Only Controller
    │   └── HTTP Request - Login
    │       └── JSON Extractor - accessToken
    ├── HTTP Request - Get Products
    │   ├── Response Assertion
    │   └── JSON Assertion (در صورت نیاز)
    └── HTTP Request - Create Order
        ├── HTTP Header Manager - Authorization
        ├── Response Assertion
        └── JSON Extractor - orderId
نمونه درخواست‌ها
ورود:

http
POST /api/login
Content-Type: application/json
json
{
  "username": "${username}",
  "password": "${password}"
}
در پاسخ فرض کن چنین ساختاری داریم:

json
{
  "accessToken": "eyJ...",
  "userId": 123
}
با JSON Extractor مقدار accessToken را در متغیر accessToken ذخیره کن.

دریافت محصولات:

http
GET /api/products
Authorization: Bearer ${accessToken}
ثبت سفارش:

http
POST /api/orders
Authorization: Bearer ${accessToken}
Content-Type: application/json
json
{
  "productId": "${productId}",
  "quantity": 1
}
معیارهای قبولی
ورود موفق باشد و توکن استخراج شود.
درخواست‌های محصولات و سفارش با توکن ارسال شوند.
پاسخ ثبت سفارش کد موفقیت مورد انتظار، مثلاً 201، داشته باشد.
فیلد orderId در پاسخ سفارش وجود داشته باشد.
در گزارش، میانگین زمان پاسخ، نرخ خطا و تعداد درخواست‌ها را بررسی کنی.


-----
فایل های نهایی خواسته شده را طبق سوال اماده کن . میخوام نمره کاملی بگیرم 