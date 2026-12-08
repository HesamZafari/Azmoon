قدم اول: راه‌اندازی Collection و Environment در Postman ۱. برنامه Postman را باز کنید. ۲. یک Collection جدید بسازید و نام آن را Online Store API Tests بگذارید. ۳. در سمت چپ (یا بالا سمت راست)، یک Environment جدید بسازید (نام آن را مثلاً Local Environment بگذارید). ۴. در این Environment، یک متغیر (Variable) به نام base_url تعریف کنید و مقدار Initial Value و Current Value آن را http://localhost:8000 قرار دهید. ۵. مطمئن شوید که این Environment را در بالا سمت راست Postman انتخاب کرده‌اید. قدم دوم: ساخت اولین Request (ورود / Login) برای اینکه بتوانیم سفارش ثبت کنیم، به احتمال زیاد نیاز به توکن کاربری داریم. (بر اساس کاتالوگی که در مراحل قبل ساختیم). ۱. در Collection خود، یک Request جدید اضافه کنید. نام آن را 1. Login User بگذارید. ۲. متد را روی POST قرار دهید. ۳. آدرس (URL) را به این شکل بنویسید: {{base_url}}/login ۴. به تب Body بروید، نوع raw و سپس JSON را انتخاب کنید. بدنه زیر را وارد کنید: content_copy json { "username": "testuser", "password": "password123" } ۵. حالا به تب Tests بروید. ما باید کدی بنویسیم که توکن را از پاسخ سرور بگیرد و برای مراحل بعد ذخیره کند. این کد را آنجا کپی کنید: content_copy javascript // بررسی اینکه وضعیت پاسخ 200 باشد pm.test("Status code is 200", function () { pm.response.to.have.status(200); });

// استخراج توکن و ذخیره آن در Environment var jsonData = pm.response.json(); if (jsonData.token) { pm.environment.set("auth_token", jsonData.token); console.log("Token saved: " + jsonData.token); } کار شما در این مرحله: ابتدا Mock Server خود را اجرا کنید (python -m uvicorn mock_api:app --reload --port 8000). سپس این Request را در Postman اجرا (Send) کنید. آیا وضعیت 200 برمی‌گردد و توکن با موفقیت در Environment ذخیره می‌شود؟ (می‌توانید روی آیکون چشم در بالا سمت راست Postman کلیک کنید تا متغیرهای Environment را ببینید). قدم اصلاحی: ساخت درخواست ثبت‌نام (Register) ۱. در همان Collection (Online Store API Tests)، یک Request جدید بسازید. برای اینکه ترتیب اجرا مشخص باشد، نامش را 0. Register User بگذارید و آن را قبل از 1. Login User قرار دهید (می‌توانید درخواست‌ها را با drag-and-drop جابجا کنید). ۲. متد را روی POST قرار دهید. ۳. آدرس (URL) را به این شکل بنویسید: {{base_url}}/register ۴. به تب Body بروید، نوع raw و JSON را انتخاب کرده و دقیقاً همان اطلاعات قبلی را وارد کنید: content_copy json { "username": "testuser", "password": "password123" } ۵. به تب Tests بروید و این کد را برای بررسی موفقیت‌آمیز بودن ثبت‌نام اضافه کنید: conten ۱. در درخواست 0. Register User، به تب Tests بروید و کدهای قبلی را پاک کرده و این کد را جایگزین کنید که با ساختار خروجی ما مطابقت دارد: content_copy javascript // بررسی اینکه وضعیت پاسخ 201 Created باشد pm.test("Status code is 201", function () { pm.response.to.have.status(201); });

// بررسی اینکه خروجی شامل user_id و username صحیح باشد pm.test("Response contains user_id and username", function () { var jsonData = pm.response.json(); pm.expect(jsonData).to.have.property("user_id"); pm.expect(jsonData.username).to.eql("testuser"); }); }); کار شما در این مرحله: ۱. مطمئن شوید Mock Server در حال اجراست. ۲. ابتدا درخواست 0. Register User را اجرا (Send) کنید. باید پاسخ 201 Created با پیام موفقیت‌آمیز دریافت کنید. ۳. بلافاصله بعد از آن، درخواست 1. Login User را دوباره اجرا کنید.

این مرحله در چالش شما بسیار کلیدی است، زیرا نشان‌دهنده استخراج پویای داده‌ها (Dynamic Data Extraction) است که یکی از اهداف اصلی Integration Testing در چالش شماست. قدم سوم: ساخت درخواست Login و استخراج توکن ۱. در سمت چپ، روی Collection خود کلیک راست کرده و Add Request را بزنید. نام آن را 1. Login User بگذارید. ۲. نوع درخواست را روی POST تنظیم کنید و آدرس زیر را در نوار آدرس قرار دهید: {{base_url}}/users/login ۳. به تب Body بروید، گزینه raw و سپس JSON را انتخاب کنید و اطلاعات کاربری که در مرحله قبل ثبت‌نام کردیم را وارد کنید: content_copy json { "username": "testuser", "password": "password123" } ۴. حالا به تب Tests بروید. ما در اینجا کدی می‌نویسیم که بررسی کند آیا لاگین موفق بوده و سپس توکن (access_token) را از خروجی بردارد و در متغیر auth_token که قبلاً ساختیم ذخیره کند. این کد را وارد کنید: content_copy javascript // بررسی اینکه وضعیت پاسخ 200 OK باشد pm.test("Status code is 200", function () { pm.response.to.have.status(200); });

// استخراج توکن و ذخیره در متغیر محیطی (Environment Variable) pm.test("Token is extracted and saved to environment", function () { var jsonData = pm.response.json();

// اطمینان از اینکه فیلد access_token در خروجی وجود دارد
pm.expect(jsonData).to.have.property("access_token");

// ذخیره توکن در متغیر auth_token
pm.environment.set("auth_token", jsonData.access_token);

}); ۵. درخواست را ذخیره (Save) کنید و دکمه Send را بزنید. تاییدیه این مرحله: آیا در پایین صفحه وضعیت 200 OK دریافت کردید و هر دو تست پاس شدند؟ همچنین، برای اطمینان صد در صد، در بالا سمت راست روی دکمه Environment quick look (آیکون شبیه به یک چشم) کلیک کنید. آیا مقدار توکن را در مقابل متغیر auth_token مشاهده می‌کنید؟

ساخت درخواست 2. Get Products ۱. در کالکشن Online Store API Tests روی سه نقطه کلیک کنید و Add Request را بزنید. ۲. نام این درخواست را 2. Get Products بگذارید. ۳. متد (Method) را روی GET قرار دهید. ۴. در قسمت آدرس (URL) بنویسید: {{base_url}}/products ۵. تنظیم احراز هویت (مهم): • زیر نوار آدرس، به تب Authorization بروید. • در منوی کشویی Type، گزینه Bearer Token را انتخاب کنید. • در کادر متنی که روبروی Token ظاهر می‌شود، دقیقاً بنویسید: {{auth_token}} (با این کار، Postman به صورت خودکار توکنی که در مرحله Login گرفتیم را در هدر درخواست قرار می‌دهد). ۶. نوشتن اسکریپت تست (Test Script): به تب Tests بروید و کدهای زیر را کپی و آنجا پیست کنید: content_copy // ۱. بررسی اینکه وضعیت پاسخ 200 (موفقیت‌آمیز) باشد pm.test("Status code is 200", function () { pm.response.to.have.status(200); });

// ۲. استخراج آیدی یک محصول و ذخیره آن برای مراحل بعدی pm.test("Save first product_id for cart", function () { var jsonData = pm.response.json();

// مطمئن می‌شویم که آرایه محصولات خالی نیست
pm.expect(jsonData.products.length).to.be.above(0);

// آیدی اولین محصول موجود در لیست را می‌گیریم
let firstProductId = jsonData.products[0].id;

// آیدی را در Environment ذخیره می‌کنیم تا هاردکد نکرده باشیم
pm.environment.set("product_id", firstProductId);

console.log("Saved Product ID: " + firstProductId);

});۷. دکمه Save را بزنید و سپس Send را کلیک کنید. چه اتفاقی باید بیفتد؟ • باید کد وضعیت (Status) 200 OK بگیرید. • در تب Body (پایین صفحه)، باید لیست محصولات را با فرمت JSON ببینید (مثلاً لپ‌تاپ، گوشی و…). • اگر روی آیکون چشم (Environment quick look) در گوشه بالا سمت راست Postman کلیک کنید، باید ببینید که متغیری به نام product_id اضافه شده و مقدار عددی (مثلاً 1) گرفته است.

• در Postman: در تب Authorization، نوع را روی Bearer Token بگذارید و در کادر Token فقط متغیر {{auth_token}} را قرار دهید. لطفاً این مورد را در پستمن تست کنید و اگر سبز شد، سریعاً بفرمایید تا ریکوئست بعدی (افزودن به سبد خرید) را بسازیم.

می‌رویم سراغ قدم ۳: افزودن محصول به سبد خرید (Add to Cart). در Postman یک Request جدید بسازید و تنظیمات زیر را انجام دهید:

آدرس و متد: o متد: POST o آدرس: {{base_url}}/cart
احراز هویت (Authorization): o در تب Authorization، نوع را روی Bearer Token بگذارید و در کادر Token مقدار {{auth_token}} را بنویسید (مانند مرحله قبل).
بدنه درخواست (Body): o به تب Body بروید، گزینه raw را انتخاب کنید و فرمت را روی JSON بگذارید. o از متغیر product_id که در مرحله قبل ذخیره کردیم استفاده می‌کنیم: content_copy json { "product_id": {{product_id}}, "quantity": 1 } (دقت کنید که {{product_id}} چون عدد است، در Postman نیازی به کوتیشن ندارد)
تست‌ها (Tests): o در تب Tests کدهای زیر را برای تایید اضافه شدن به سبد خرید بنویسید:
pm.test("Status code is 200", function () { pm.response.to.have.status(200); });

pm.test("Item added to cart successfully", function () { var jsonData = pm.response.json(); pm.expect(jsonData.message).to.eql("Item added to cart"); });

قدم ۴: ثبت سفارش (Checkout) ۱. یک درخواست جدید (Add Request) در Postman بسازید و نام آن را 4. Create Order بگذارید. ۲. متد را روی POST تنظیم کنید. ۳. آدرس (URL) را وارد کنید: {{base_url}}/orders ۴. به تب Authorization بروید، Type را روی Bearer Token تنظیم کنید و مقدار Token را {{auth_token}} قرار دهید. (از آنجایی که سبد خرید در سمت سرور برای کاربر شما ذخیره شده، معمولاً در این سرویس نیازی به ارسال Body نداریم). ۵. به تب Tests بروید و کدهای زیر را برای بررسی موفقیت و استخراج شناسه سفارش قرار دهید: content_copy javascript // بررسی اینکه درخواست با موفقیت ثبت شده است (معمولا کد 200 یا 201) pm.test("Status code is 200 or 201", function () { pm.expect(pm.response.code).to.be.oneOf([200, 201]); });

// استخراج order_id برای مراحل پرداخت pm.test("Save order_id for payment", function () { var jsonData = pm.response.json();

// فرض می‌کنیم شناسه سفارش در فیلدی به نام order_id برمی‌گردد
// اگر ساختار خروجی شما متفاوت است (مثلا id)، این قسمت را تغییر دهید
let orderId = jsonData.order_id || jsonData.id;

pm.environment.set("order_id", orderId);
console.log("Saved Order ID: " + orderId);

}); روی Send کلیک کنید. اگر تست پاس شد، در بخش Response باید اطلاعات سفارش جدید را ببینید.

مرحله بررسی وضعیت سفارش (Get Order Status) برای تکمیل کامل سناریوی End-to-End جا ماند. برای اضافه کردن این مرحله در Postman، یک Request جدید (بعد از مرحله پرداخت) بسازید و تنظیمات زیر را اعمال کنید: نام درخواست: Get Order Status متد: GET آدرس (URL): {{base_url}}/orders/{{order-id}} (دقت کنید که {{order-id}} همان متغیری است که در مرحله ایجاد سفارش ذخیره کردیم). تب Authorization: • نوع (Type) را روی Bearer Token تنظیم کنید. • در فیلد Token متغیر {{auth_token}} را قرار دهید. تب Body: • برای درخواست‌های GET نیازی به Body نداریم. روی none تنظیم باشد. تب Tests (برای اعتبارسنجی وضعیت): هدف ما این است که مطمئن شویم پس از پرداخت موفق، وضعیت سفارش تغییر کرده است (مثلاً به PAID یا COMPLETED، بسته به چیزی که در ماک سرور تعریف کرده‌اید). این کد را در تب Tests قرار دهید: content_copy javascript pm.test("Status code is 200", function () { pm.response.to.have.status(200); });

pm.test("Order status is updated to PAID", function () { var jsonData = pm.response.json(); // کلمه PAID بستگی به لاجیک ماک سرور شما دارد، ممکن است completed یا paid باشد pm.expect(jsonData.status).to.eql("PAID"); }); تست سناریوی کامل: حالا که تمام سرویس‌ها را دارید، برای تست یکپارچگی (Integration) واقعی، کلکسیون خود را به این ترتیب و پشت سر هم اجرا کنید:

Login (برای ست شدن توکن)
Get Products (اختیاری - برای گرفتن آیدی محصول)
Add to Cart (اضافه کردن به سبد خرید)
Create Order (تولید order-id و ذخیره آن)
Payment (پرداخت با استفاده از order-id)
Get Order Status (بررسی نهایی وضعیت سفارش) لطفاً این درخواست را اضافه کنید و در صورت بروز هرگونه ارور، پیام آن را ارسال کنید.
یایید تست‌های منفی (Negative Tests) را قدم به قدم در پستمن پیاده‌سازی کنیم. طبق بررسی کاتالوگ و کد ماک سرور، اولین و ساده‌ترین تست منفی مربوط به ورود ناموفق است. قدم اول: تست ورود با اطلاعات نامعتبر (Invalid Login) در این سناریو می‌خواهیم مطمئن شویم که اگر کاربر نام کاربری یا رمز عبور اشتباهی وارد کرد، سیستم وضعیت 401 Unauthorized را برمی‌گرداند. لطفاً در کالکشن پستمن خود یک ریکوئست جدید با مشخصات زیر بسازید:

نام ریکوئست: Login - Invalid Credentials
متد: POST
آدرس (URL): {{base_url}}/login
بدنه (Body): از نوع raw و JSON انتخاب کنید و مقادیر اشتباهی بفرستید: content_copy json { "username": "wrong_user", "password": "wrong_password" } این ریکوئست را ارسال (Send) کنید. بر اساس منطق ماک سرور، باید کد وضعیت (Status Code) برابر با 401 Unauthorized دریافت کنید. لطفاً این مرحله را انجام دهید و به من بگویید آیا کد ۴۰۱ را دریافت کردید تا به سراغ تست منفی بعدی (مثلاً دسترسی بدون توکن یا موجودی ناکافی کالا) برویم. حالا که ریکوئست درست کار می‌کند، باید یک تست اسکریپت برای آن بنویسیم تا پستمن به صورت خودکار بررسی کند که آیا سرور واقعاً خطای 401 Unauthorized را برمی‌گرداند یا خیر. در پستمن، برای همین ریکوئست Login - Invalid Credentials، به تب Tests بروید و کد زیر را در آن قرار دهید: content_copy javascript pm.test("Status code is 401 Unauthorized", function () { pm.response.to.have.status(401); });
pm.test("Response contains error message", function () { var jsonData = pm.response.json(); pm.expect(jsonData.detail).to.exist; }); حالا ریکوئست را Send کنید و در پایین صفحه، تب Test Results را بررسی کنید. آیا هر دو تست سبز (Pass) شدند؟ اگر بله، به من اطلاع دهید تا سراغ تست منفی بعدی (دسترسی غیرمجاز) برویم.

بسیار عالی! حالا که تست لاگین نامعتبر با موفقیت انجام شد، به سراغ تست منفی بعدی می‌رویم: دسترسی غیرمجاز (Unauthorized Access). در این تست می‌خواهیم بررسی کنیم که اگر یک کاربر بدون داشتن توکن (بدون اینکه لاگین کرده باشد) سعی کند به یک سرویس محافظت‌شده مثل لیست محصولات دسترسی پیدا کند، سیستم چه رفتاری نشان می‌دهد. مراحل زیر را در پستمن انجام دهید:

یک ریکوئست جدید (Add Request) بسازید و نام آن را Get Products - Unauthorized بگذارید.
متد را روی GET تنظیم کنید و آدرس را {{base_url}}/products قرار دهید.
مهم: به تب Authorization بروید و نوع (Type) را روی No Auth تنظیم کنید. (این کار باعث می‌شود هیچ توکنی ارسال نشود).
به تب Tests بروید و کد زیر را برای بررسی خطا قرار دهید: content_copy javascript pm.test("Status code is 401 Unauthorized", function () { pm.response.to.have.status(401); });
روی Send کلیک کنید. حالا به سراغ تست منفی سوم می‌رویم: افزودن محصول نامعتبر به سبد خرید (Add to Cart - Invalid Product). هدف این تست بررسی رفتار سیستم زمانی است که یک شناسه محصول (product_id) که وجود ندارد به سبد خرید ارسال می‌شود. مراحل زیر را انجام دهید:
یک ریکوئست جدید بسازید و نام آن را Add to Cart - Invalid Product بگذارید.
متد را روی POST و آدرس را {{base_url}}/cart تنظیم کنید.
در تب Authorization، نوع را روی Bearer Token تنظیم کرده و مقدار {{auth_token}} را وارد کنید.
در تب Body، حالت raw و JSON را انتخاب کنید و یک شناسه نامعتبر بفرستید: content_copy json { "product_id": 99999 }
در تب Tests کدهای زیر را قرار دهید (معمولاً انتظار داریم ارور 404 یا 400 دریافت کنیم): content_copy javascript pm.test("Status code is 404 or 400", function () { pm.expect(pm.response.code).to.be.oneOf([400, 404]); });
روی Send کلیک کنید.
، طبق بررسیِ کارهایی که تا الان انجام دادیم، ما تمام مراحل سوال اول (تست‌های یکپارچگی API در Postman شامل مسیرهای موفقیت‌آمیز مثل ثبت‌نام، لاگین، دریافت محصولات و افزودن به سبد خرید، و همچنین مسیرهای خطا/Reject Paths) را با موفقیت انجام داده‌ایم و حتی ساختار گزارش نهایی (report.md) و کدِ Mock API را هم کامل کردیم.
بنابراین سوال اول کاملاً تمام شده است. لطفاً سوال دوم را بفرستید تا مرحله به مرحله با هم حل آن را شروع کنیم! ر اساس تصویری که ارسال کردید، بخش دوم چالش (End-to-End Scenario Flow) دقیقاً روی جریان کامل و پیوسته داده‌ها و حفظ وضعیت (State) تمرکز دارد. در مرحله قبل (سوال ۱)، ما تست‌های Integration را نوشتیم که بیشتر روی کارکرد درستِ تک‌تک سرویس‌ها با استفاده از متغیرها تمرکز داشت. اما در این مرحله، ممتحن می‌خواهد ببیند آیا شما می‌توانید یک سناریوی کامل تجاری (Business Flow) را از صفر تا صد، با در نظر گرفتن مسیرهای موفق و مسیرهای خطا/لغو پیاده‌سازی کنید یا خیر. برای گرفتن نمره کامل در این بخش، باید دقیقاً قدم‌های زیر را در Postman پیاده‌سازی کنیم. مفهوم دقیق سوال ۲ (چه چیزی از شما می‌خواهند؟) ۱. اجرای سناریوی پیوسته: درخواست‌ها نباید پراکنده باشند. باید مثل یک کاربر واقعی عمل کنید (ورود -> دیدن محصول -> سبد خرید -> ثبت سفارش -> پرداخت). ۲. وابستگی به State: اگر در مرحله قبل سفارشی ثبت شد، مرحله پرداخت باید دقیقاً روی همان ID سفارش کار کند. ۳. مسیرهای جایگزین (لغو/شکست): فقط نباید مسیرهای موفق (Happy Path) را تست کنید. باید نشان دهید اگر کاربر سفارشش را لغو کرد یا پرداختش خطا خورد، سیستم چگونه رفتار می‌کند. ۴. انتقال پویای داده‌ها: (بسیار مهم - خط قرمز ممتحن) هیچ دیتای ثابتی (Hardcode) نباید استفاده شود. همه چیز باید با متغیرهای محیطی ({{order_id}} و …) پاس داده شود.
گام به گام کارهایی که باید در Postman انجام دهیم: من پیشنهاد می‌کنم در کالکشن Postman خود، یک پوشه (Folder) جدید به نام 2. E2E Scenarios بسازید و داخل آن دو پوشه دیگر ایجاد کنید: پوشه اول: مسیر موفقیت (Happy Path Flow) این مسیر شبیه کارهایی است که در مرحله قبل کردیم، اما با تاکید بر بررسی نهایی وضعیت (State).

Login: لاگین کنید و توکن را بگیرید (پویا).

Get Products: لیست محصولات را بگیرید و شناسه یکی را ذخیره کنید (پویا).

Add to Cart: محصول را به سبد خرید اضافه کنید.

Create Order: سفارش را ثبت کنید و order_id را در متغیر محیطی ذخیره کنید.

Payment: درخواست پرداخت را برای {{order_id}} ارسال کنید.

Verify Final State (جدید و مهم): یک درخواست GET /orders/{{order_id}} بفرستید. در بخش Tests باید حتماً چک کنید که وضعیت سفارش (status) به PAID یا COMPLETED تغییر کرده باشد. این نشان‌دهنده تغییر State سیستم است. پوشه دوم: مسیرهای جایگزین و شکست (Alternative & Reject Paths) اینجا جایی است که نمره اصلی این سوال نهفته است. باید سناریوهای زیر را بسازید: سناریو A: لغو سفارش (Order Cancellation)

Create Order: یک سفارش جدید ثبت کنید و order_id_to_cancel را ذخیره کنید.

Cancel Order: درخواستی برای لغو این سفارش بفرستید (بستگی به طراحی API شما دارد، مثلاً POST /orders/{{order_id_to_cancel}}/cancel یا DELETE /orders/...).

Verify Cancelled State: با GET /orders/{{order_id_to_cancel}} چک کنید که وضعیت (status) سفارش به CANCELLED تغییر کرده باشد. سناریو B: خطای منطقی در پرداخت (Logical Failure)

Pay Cancelled Order: سعی کنید برای سفارشی که در مرحله قبل لغو کردید (order_id_to_cancel)، درخواست پرداخت (POST /payment) بفرستید.

Test Failure: در بخش Tests بررسی کنید که سرور کد خطای مناسب (مثلاً 400 Bad Request یا 422) برگرداند و اجازه پرداخت ندهد. قدم بعدی ما چیست؟ برای اینکه این سناریوها را در Postman و سرور Mock خود پیاده کنیم، نیاز دارم بدانم آیا در کاتالوگ API شما (که در تصویر فقط بخش کوچکی از آن پیداست)، Endpoint خاصی برای لغو سفارش (Cancel Order) یا تغییر وضعیت تعریف شده است؟ اگر کاتالوگ API (جدول پایین تصویر) را کامل‌تر دارید یا می‌دانید مسیرهای لغو و پرداخت دقیقاً چه هستند، به من بگویید تا کدهای دقیق Test در Postman و آپدیت‌های لازم برای فایل پایتون Mock Server را برای این سناریوها مرحله به مرحله به شما بدهم. چالش دوم را قدم به قدم، منطقی و با دقت شروع می‌کنیم. فرض می‌کنیم پوشه‌های E2E - Happy Path Flow و E2E - Alternative Paths را در کالکشن خود ساخته‌اید. ابتدا کار را با پوشه E2E - Happy Path Flow شروع می‌کنیم. هدف در اینجا شبیه‌سازی یک خرید کامل و موفق است. قدم اول (پوشه E2E - Happy Path Flow): درخواست لاگین و ذخیره پویا توکن یک درخواست جدید در پوشه E2E - Happy Path Flow بسازید و تنظیمات زیر را روی آن اعمال کنید:

نام درخواست: 1. Login and Get Token

نوع متد: POST

آدرس (URL): {{base_url}}/users/login

تب Body: حالت raw و فرمت JSON را انتخاب کنید و اطلاعات یک کاربر معتبر را وارد کنید: content_copy json { "username": "testuser", "password": "password123" }

تب Tests (بسیار مهم برای پاس دادن پویا دیتا): کد زیر را وارد کنید تا توکن به طور خودکار در محیط (Environment) ذخیره شود: content_copy javascript pm.test("Status code is 200", function () { pm.response.to.have.status(200); });

pm.test("Extract and save token", function () { var jsonData = pm.response.json(); pm.expect(jsonData).to.have.property('access_token'); // ذخیره توکن در متغیر محیطی برای درخواست‌های بعدی pm.environment.set("access_token", jsonData.access_token); }); اقدام شما: این درخواست را بسازید، آن را Send کنید و مطمئن شوید که تست‌ها سبز (Pass) می‌شوند و متغیر access_token در Environment شما مقداردهی شده است.

ادامه مسیر: قدم دوم (پوشه E2E - Happy Path Flow) - دریافت محصولات حالا که توکن را در مرحله قبل پویا ذخیره کردیم، باید لیست محصولات را بگیریم و شناسه (ID) یکی از آن‌ها را برای مرحله بعد ذخیره کنیم. یک ریکوئست جدید زیرِ ریکوئست لاگین در همان پوشه بسازید:

نام درخواست: 2. Get Products
نوع متد: GET
آدرس (URL): {{base_url}}/products
تب Authorization: نوع (Type) را روی Bearer Token تنظیم کنید و در کادر Token عبارت {{access_token}} را بنویسید (این همان توکنی است که در قدم اول ذخیره شد).
تب Tests: کد زیر را قرار دهید تا آیدی اولین محصول موجود در لیست به صورت خودکار در متغیرها ذخیره شود: content_copy javascript pm.test("Status code is 200", function () { pm.response.to.have.status(200); });
pm.test("Extract and save product_id", function () { var jsonData = pm.response.json();

// بررسی می‌کنیم که لیست محصولات خالی نباشد
pm.expect(jsonData).to.be.an('array').that.is.not.empty;

// آیدی اولین محصول را استخراج و ذخیره می‌کنیم
var firstProductId = jsonData[0].id;
pm.environment.set("product_id", firstProductId);

console.log("Saved Product ID: " + firstProductId);

}); اقدام شما: این درخواست را Send کنید. بررسی کنید که لیست محصولات برگشته باشد (کد 200) و در بخش Environment متغیر product_id مقدار گرفته باشد. نتیجه را به من اطلاع دهید تا گام بعدی (افزودن به سبد خرید) را پیاده‌سازی کنیم. اما نکته بسیار مهمی که در E2E باید به آن دقت کنید زنجیره دیتا (Chaining) است. چون ریکوئست‌ها را کپی کرده‌اید، باید مطمئن شویم که تب Tests در ریکوئست Create Order خروجی را برای ریکوئست‌های بعدی ذخیره می‌کند. لطفاً این تغییرات را روی ریکوئست‌های کپی شده در پوشه E2E - Happy Path Flow اعمال کنید: ۱. در ریکوئست 4. Create Order: به تب Tests بروید و مطمئن شوید کد زیر برای استخراج و ذخیره order_id وجود دارد: content_copy javascript pm.test("Status code is 200 or 201", function () { pm.response.to.be.oneOf([200, 201]); });

pm.test("Extract and save order_id", function () { var jsonData = pm.response.json(); pm.expect(jsonData).to.have.property('order_id'); // ممکن است در API شما id باشد، بر اساس ریسپانس تنظیم کنید

pm.environment.set("order_id", jsonData.order_id);
console.log("Saved Order ID: " + jsonData.order_id);

}); ۲. در ریکوئست 5. Payment و 6. Get Order Status: مطمئن شوید در URL یا Body (هر جا که نیاز به آیدی سفارش است)، به جای عدد ثابت، از متغیر {{order_id}} استفاده کرده باشید. تست نهایی این بخش (اجرای خودکار جریان): برای اینکه ثابت کنید این یک سناریوی یکپارچه E2E است، نیازی نیست یکی یکی Send بزنید.

روی پوشه E2E - Happy Path Flow کلیک راست (یا روی سه نقطه کلیک) کنید.
گزینه Run folder را انتخاب کنید.
دکمه Run آبی رنگ را بزنید. آیا تمام ریکوئست‌ها به ترتیب با موفقیت پاس شدند و سبز شدند؟ اگر بله، به سراغ پیاده‌سازی مسیر لغو سفارش (Alternative Paths) برویم.
پس جریان موفق (Happy Path) کاملاً یکپارچه کار می‌کند. حالا به سراغ پوشه E2E - Alternative Paths می‌رویم. مهم‌ترین سناریوی جایگزین/منفی در اینجا، ایجاد سفارش، لغو آن، و سپس تلاش ناموفق برای پرداخت است. این سناریو به خوبی مدیریت وضعیت (State Management) را در سیستم شما تست می‌کند. برای شروع این بخش، لطفاً مراحل زیر را به ترتیب انجام دهید: قدم اول: آماده‌سازی سناریوی لغو سفارش ۱. ریکوئست Create Order را از پوشه قبلی کپی (Duplicate) کرده و به پوشه E2E - Alternative Paths منتقل کنید. (ما به یک سفارش جدید برای لغو کردن نیاز داریم تا دیتای تست قبلی خراب نشود). ۲. یک ریکوئست جدید به نام Cancel Order در همین پوشه بسازید. • متد و URL این ریکوئست را بر اساس مستندات Mock API خود تنظیم کنید (معمولاً چیزی شبیه POST /orders/{{order_id}}/cancel یا ارسال یک PUT با وضعیت لغو شده است). ۳. یک ریکوئست Payment هم کپی کنید و در انتهای این پوشه قرار دهید. قدم دوم: تب Tests برای Cancel Order در تب Tests مربوط به ریکوئست Cancel Order، بررسی کنید که عملیات لغو موفقیت‌آمیز بوده باشد (کد 200) و وضعیت سفارش به cancelled تغییر کرده باشد: content_copy javascript pm.test("Status code is 200", function () { pm.response.to.have.status(200); });

// بسته به ساختار ریسپانس Mock API شما ممکن است متفاوت باشد pm.test("Order status is cancelled", function () { var jsonData = pm.response.json(); pm.expect(jsonData.status).to.eql("cancelled"); }); لطفاً این ریکوئست‌ها را در پوشه E2E - Alternative Paths بچینید و ریکوئست Cancel Order را اجرا کنید. آیا لغو سفارش با موفقیت انجام شد؟ اگر بله، به من اطلاع دهید تا تب Tests مربوط به ریکوئست Payment (که حالا باید خطا بدهد) را با هم تنظیم کنیم تا گزارش نهایی (report.md) را نیز آپدیت کنیم.

====خب اگه رجیستر و سفارش و لاگینو نداشته باشم که order id ندارم اما تو گفتی فقط سرویس create رو بیارم که بهم خطا میده

کاملاً حق با شماست و نکته بسیار دقیقی را اشاره کردید! در تست‌های End-to-End، ما وابستگی وضعیت (State Dependency) داریم و ریکوئست Create Order بدون توکن (از لاگین) و بدون داشتن محصول در سبد خرید، با خطا مواجه می‌شود. برای اینکه پوشه E2E - Alternative Paths کاملاً مستقل و درست کار کند، باید مراحل پیش‌نیاز را هم به آن اضافه کنیم. اصلاحیه قدم اول (آماده‌سازی پیش‌نیازها برای مسیر جایگزین): لطفاً ریکوئست‌های زیر را از پوشه Happy Path کپی کرده و به ترتیب در ابتدای پوشه E2E - Alternative Paths قرار دهید: ۱. Login and Get Token (برای دریافت و ست کردن access_token) ۲. Add to Cart (برای قرار دادن محصول در سبد خرید - اگر نیاز به product_id دارد، ریکوئست Get Products را هم کپی کنید) ۳. Create Order (حالا این ریکوئست بدون خطا اجرا می‌شود و یک سفارش جدید می‌سازد) نکته مهم برای Create Order در این پوشه: در تب Tests مربوط به این Create Order جدید، آیدی سفارش را در یک متغیر مجزا (مثلاً cancelled_order_id) ذخیره کنید تا متغیر order_id مسیر موفق شما بازنویسی نشود: content_copy javascript var jsonData = pm.response.json(); pm.environment.set("cancelled_order_id", jsonData.id); // با توجه به ساختار Mock API خود کلید id یا order_id را قرار دهید پس از چیدن این پیش‌نیازها، ریکوئست Cancel Order را بسازید و آدرس آن را با {{cancelled_order_id}} تنظیم کنید. لطفاً این ترکیب را تست کنید. آیا ایجاد سفارش و لغو آن حالا بدون مشکل انجام شد؟ سیار عالی! این یعنی مدیریت State در سیستم شما به درستی عمل کرده است و یک سفارش لغو شده داریم. قدم سوم: تست منفی (Negative Test) برای پرداخت حالا باید مطمئن شویم که سیستم اجازه پرداخت برای سفارشی که لغو شده است را نمی‌دهد. ۱. یک ریکوئست Payment در انتهای پوشه E2E - Alternative Paths اضافه کنید (می‌توانید از پوشه قبلی کپی بگیرید). ۲. آدرس (URL) آن را طوری تغییر دهید که از متغیر سفارش لغو شده استفاده کند. مثلاً: {{base_url}}/orders/{{cancelled_order_id}}/pay ۳. در تب Tests این ریکوئست، ما انتظار خطا داریم، نه موفقیت. کدهای زیر را قرار دهید: content_copy javascript // انتظار داریم سرور خطای 400 (یا کد خطای مربوطه در Mock API شما) برگرداند pm.test("Status code is 400 Bad Request", function () { pm.response.to.have.status(400); });

// بررسی پیام خطا pm.test("Check error message for cancelled order", function () { var jsonData = pm.response.json(); // اگر کلید ارور در سیستم شما متفاوت است (مثلاً message)، آن را تغییر دهید pm.expect(jsonData.error).to.include("Cannot pay a cancelled order"); }); قدم چهارم: تایید نهایی وضعیت (Verify Cancelled State) به عنوان آخرین مرحله در این پوشه، ریکوئست Get Order Status را اضافه کنید تا مطمئن شوید وضعیت سفارش با تلاش ناموفق برای پرداخت، تغییری نکرده است: • آدرس: {{base_url}}/orders/{{cancelled_order_id}} • تب Tests: content_copy javascript pm.test("Order status is still CANCELLED", function () { var jsonData = pm.response.json(); pm.expect(jsonData.status).to.eql("cancelled"); }); لطفاً ریکوئست پرداخت را اجرا کنید. آیا سیستم همان‌طور که انتظار می‌رفت خطای 400 داد و تست‌های Postman سبز شدند؟ (پس از تایید شما، متن گزارش report.md را برای این بخش آماده می‌کنم).

گزارش نهایی تست‌های End-to-End (E2E) و یکپارچه‌سازی
۱. تحلیل جریان داده (Data Flow Analysis)
در سناریوهای تست شده، جریان داده‌ها بین سرویس‌های مختلف به درستی و به صورت پویا مدیریت شد. متغیرهای کلیدی در سطح محیط (Environment Variables) ذخیره و در درخواست‌های بعدی استفاده شدند:

احراز هویت: دریافت access_token از سرویس Login و پاس دادن آن در هدر (Bearer Token) برای درخواست‌های نیازمند احراز هویت.
موجودیت‌ها: استخراج product_id از لیست محصولات و انتقال آن به سرویس سبد خرید (Cart). استخراج order_id (و cancelled_order_id) از سرویس ثبت سفارش و استفاده از آن برای فرآیندهای پرداخت و لغو.
۲. وابستگی وضعیت (State Dependency)
تست‌ها نشان دادند که سیستم به درستی وابستگی‌های وضعیتی را درک و مدیریت می‌کند:

پرداخت تنها در صورتی موفقیت‌آمیز است که سفارش ابتدا با موفقیت ایجاد شده باشد (وضعیت CREATED).
پس از پرداخت موفق، وضعیت سفارش به درستی به PAID تغییر می‌کند و سرویس پیگیری وضعیت (Order Status) این تغییر را منعکس می‌کند.
۳. تحلیل مسیرهای خطا و جایگزین (Alternative & Reject Paths)
در مسیر جایگزین (لغو سفارش)، رفتار سیستم در برابر شرایط نامعتبر بررسی شد:

سفارش با موفقیت به وضعیت CANCELLED تغییر یافت.
تست منفی (Negative Test): تلاش برای پرداخت سفارشی که لغو شده است (POST /orders/{id}/pay) به درستی با خطای 400 Bad Request و پیام منطقی "Cannot pay a cancelled order" مسدود شد. این نشان‌دهنده امنیت و صحت منطق تجاری (Business Logic) است.
۴. نتیجه‌گیری انسجام عملکردی (Functional Cohesion) بر اساس اجرای یکپارچه پوشه‌های تست در Postman، سرویس‌ها (Login, Catalog, Cart, Order, Payment) دارای انسجام عملکردی بالایی هستند. همگرایی این سرویس‌ها در کنار هم چه در مسیرهای موفق (Happy Path) و چه در مواجهه با خطا (Unhappy Path) الزامات تجاری سیستم را به طور کامل برآورده می‌کند.