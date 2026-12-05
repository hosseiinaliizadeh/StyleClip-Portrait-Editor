# Text-Guided StyleCLIP Portrait Editor

[English](#english) | [فارسی](#fa)

<a id="english"></a>
## English

StyleCLIP combines CLIP semantic guidance and StyleGAN latent editing; Gradio exposes target and editing controls.

This is a refactored educational prototype using pretrained models; no model training or production deployment is claimed.

### Installation (each repository separately)
Use 64-bit Python 3.11 (recommended baseline, not a tested compatibility guarantee), Git optionally, and internet access. Download this repository using **Code → Download ZIP**, extract it, then open a terminal in the folder containing `requirements.txt`. Do not run from inside the ZIP.

Windows PowerShell:
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip check
```
If activation is blocked, use `.\.venv\Scripts\python.exe` instead of `python` in every command, without changing execution policy.

Linux / macOS:
```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip check
```
On Debian/Ubuntu install the matching Python venv package if needed. Check `python --version` and `python -m pip --version` if imports fail. Dependencies are compatibility ranges, not an experimentally validated lockfile.

### API configuration (required)
Create a Replicate account at https://replicate.com/ and obtain your own token at https://replicate.com/account/api-tokens. Set up billing if required; hosted predictions may cost money. Copy the template in the repository root:
```powershell
Copy-Item .env.example .env
```
Linux/macOS: `cp .env.example .env`. Open `.env` in a text editor (ensure it is not `.env.txt`). Fill `REPLICATE_API_TOKEN` with your own token. Never publish it, including screenshots or logs. If exposed, revoke and replace it. `REPLICATE_MODEL` is optional; use a version identifier from the model page and verify its input/output schema against the code before changing it. No local GPU is required. Internet access to Replicate and media URLs is necessary.


Configured historical model: `orpatashnik/styleclip:7af9a66f36f97fee2fece7dcc927551a951f0022cbdd23747b9212f23fc17021`. Live inference not verified.

### Run
```bash
python app.py
```
Open the local URL printed by Gradio (usually http://127.0.0.1:7860). Keep the terminal running; Ctrl+C stops it. If the port is occupied, stop the other instance or use the URL actually printed. This is a local prototype, not a deployed public service.

### Test and usage
Upload a clear consented portrait, use English target `a face with blond hair and blue eyes`, strength 4.1 and threshold 0.15. Submit and inspect the actual output. Strength controls editing intensity; disentanglement threshold affects which latent components are changed. Identity preservation is not guaranteed. The portrait is uploaded to Replicate; use authorized or synthetic photos only. Local GPU is unnecessary.
### Troubleshooting
- Authentication (401/403): check token validity, account permissions and billing. Do not paste tokens in issues.
- Model/version not found (404/422): verify the configured version and input schema on its model page; do not blindly change model IDs.
- Timeout/network: check DNS, connectivity, service status and prediction history. Check whether a prediction already ran before retrying to avoid duplicate charges.
- Empty/invalid media: inspect the prediction output type and terminal error; hosted output schemas may change.

### Repository layout
- `app.py` — application entry point and pipeline
- `requirements.txt` — Python dependencies
- `README.md` — bilingual setup and usage
- `docs/` — demo instructions and real screenshots after testing
- `tests/` — offline structural checks
- `.gitignore` — excludes credentials and local environments
- `.env.example` — configuration template (copy, never commit the real `.env`)

### Demo and validation
After a successful run save a real screenshot or recording as `docs/before-after.jpg`. See [demo guide](docs/README.md). No fabricated result is supplied. Run `python -m unittest discover -s tests -v` for offline structure checks; these do not validate model inference. Full dependency installation and end-to-end execution remain unverified.

### References and attribution
Model: https://replicate.com/orpatashnik/styleclip. Refactored from the original course exercise; add course author/source and verify rights before public release. No blanket license is asserted for third-party assets.

---
<a id="fa"></a>
## فارسی

StyleCLIP هدایت معنایی CLIP و ویرایش فضای نهفته StyleGAN را ترکیب می‌کند؛ Gradio متن هدف و پارامترها را در اختیار کاربر قرار می‌دهد.

نمونه اولیه بازآرایی‌شده آموزشی با مدل آماده است؛ آموزش مدل توسط توسعه‌دهنده یا استقرار تولیدی ادعا نمی‌شود.

### نصب و راه‌اندازی مستقل
پایتون ۳٫۱۱ نسخه ۶۴ بیتی پیشنهاد می‌شود (سازگاری کامل هنوز تست نشده). از گزینه Code → Download ZIP در گیت‌هاب فایل را بگیرید، استخراج کنید و ترمینال را در پوشه حاوی `requirements.txt` باز کنید. اینترنت لازم است.

ویندوز (PowerShell):
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip check
```
اگر فعال‌سازی مسدود شد، به جای `python` در تمام دستورات از `.\.venv\Scripts\python.exe` استفاده کنید؛ نیازی به تغییر سیاست امنیتی نیست.

لینوکس و مک:
```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip check
```
در اوبونتو در صورت نیاز بسته venv متناسب با نسخه پایتون را نصب کنید. برای خطای Import مسیر `python -m pip --version` را بررسی کنید. نسخه وابستگی‌ها بازه پیشنهادی هستند و قفل آزمایش‌شده محسوب نمی‌شوند.

### تنظیم API (الزامی)
در https://replicate.com/ حساب بسازید و از https://replicate.com/account/api-tokens توکن شخصی بگیرید. در صورت نیاز پرداخت را فعال کنید؛ اجرای مدل ممکن است هزینه داشته باشد.
در ویندوز `Copy-Item .env.example .env` و در لینوکس/مک `cp .env.example .env` را اجرا کنید. فایل `.env` را با ویرایشگر باز کنید (پسوند txt نداشته باشد) و مقدار `REPLICATE_API_TOKEN` را وارد کنید. توکن را در گیت‌هاب، لاگ یا تصاویر منتشر نکنید؛ در صورت افشا آن را لغو و جایگزین کنید. متغیر اختیاری `REPLICATE_MODEL` تنها پس از بررسی سازگاری ورودی و خروجی مدل جدید با کد تغییر کند. GPU محلی لازم نیست اما دسترسی اینترنت به سرویس و فایل خروجی لازم است.


نسخه مدل تنظیم‌شده: `orpatashnik/styleclip:7af9a66f36f97fee2fece7dcc927551a951f0022cbdd23747b9212f23fc17021`. اجرای واقعی تأیید نشده است.

### اجرا
```bash
python app.py
```
آدرس محلی چاپ‌شده در ترمینال (معمولاً http://127.0.0.1:7860) را در مرورگر باز کنید. ترمینال باید فعال بماند؛ Ctrl+C برنامه را متوقف می‌کند. اگر پورت اشغال است نمونه قبلی را ببندید یا آدرس چاپ‌شده را باز کنید. این نسخه سرویس عمومی مستقرشده نیست.

### تست و استفاده
عکس واضح و دارای رضایت صاحب تصویر را وارد کنید، متن انگلیسی `a face with blond hair and blue eyes` و شدت ۴٫۱ و آستانه ۰٫۱۵ را تنظیم کنید. Submit و نتیجه را بررسی کنید. شدت میزان تغییر و آستانه جداسازی ویژگی‌ها را کنترل می‌کند. حفظ هویت تضمین نیست. تصویر به Replicate ارسال می‌شود؛ فقط عکس مجاز یا مصنوعی استفاده کنید. GPU محلی لازم نیست.
### رفع خطا
- 401/403: اعتبار توکن، مجوز حساب و وضعیت پرداخت را بررسی کنید؛ توکن را در Issue نگذارید.
- 404/422: نسخه مدل و ساختار ورودی را در صفحه مدل بررسی کنید؛ شناسه مدل را بدون بررسی عوض نکنید.
- Timeout یا مشکل شبکه: دسترسی شبکه و تاریخچه Prediction را بررسی کنید؛ قبل از تکرار مطمئن شوید درخواست قبلی هزینه ایجاد نکرده باشد.
- خروجی خالی یا نامعتبر: نوع خروجی مدل و خطای ترمینال را بررسی کنید؛ ساختار API ممکن است تغییر کند.

### ساختار فایل‌ها
- `app.py`: نقطه شروع و منطق برنامه
- `requirements.txt`: وابستگی‌های پایتون
- `README.md`: راهنمای دوزبانه
- `docs/`: راهنمای دمو و محل خروجی واقعی
- `tests/`: تست ساختاری آفلاین
- `.gitignore`: جلوگیری از انتشار توکن و محیط مجازی
- `.env.example`: الگوی تنظیمات؛ فایل واقعی .env را منتشر نکنید.

### دمو و وضعیت اعتبارسنجی
پس از اجرای موفق فایل `docs/before-after.jpg` را ذخیره کنید. [راهنمای تهیه دمو](docs/README.md). هیچ خروجی ساختگی درج نشده است. برای تست ساختاری `python -m unittest discover -s tests -v` را اجرا کنید؛ این تست صحت عملکرد مدل را ثابت نمی‌کند. نصب کامل وابستگی‌ها و اجرای انتهابه‌انتها هنوز تأیید نشده‌اند.

### منابع و حقوق انتشار
مدل: https://replicate.com/orpatashnik/styleclip. پروژه از تمرین آموزشی بازآرایی شده است؛ پیش از انتشار نام منبع آموزشی و مجوز استفاده از کد و تصاویر را بررسی و درج کنید.
