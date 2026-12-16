# مولد فرکانس (Frequency Generator)

اپ اندروید (Capacitor): تک‌تُن، جاروب فرکانس، ضربان دوگوشی، نویز، ذخیره تنظیمات.

## ساخت APK با گیت‌هاب و ترموکس
```
pkg install git gh
cd ~
git clone https://github.com/<USER>/<REPO>.git
cd <REPO>
# فایل‌های این پوشه را داخل ریپو کپی کنید (www، package.json، capacitor.config.json، debug.keystore، .github)
git add -A && git commit -m "frequency generator" && git push
gh run watch            # صبر تا پایان ساخت
gh run download -n frequency-generator-apk -D ~/storage/downloads
```
فایل `app-debug.apk` در پوشه Downloads گوشی قرار می‌گیرد.

نکته: `debug.keystore` را حذف نکنید. با آن APK های بعدی روی نسخه قبلی نصب می‌شوند (امضا یکسان می‌ماند).
