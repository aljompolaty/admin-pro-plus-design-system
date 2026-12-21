# Admin Pro Plus — Design System v1.0.0

**الموقع المنشور:** https://aljompolaty.github.io/admin-pro-plus-design-system/ — **PDF:** [AdminProPlus-Design-System-v1.0.pdf](AdminProPlus-Design-System-v1.0.pdf)

نظام تصميم منصة أدمن برو بلس للتدريب والاستشارات الإدارية (كتالوج + تسجيل + تعلّم إلكتروني، للأفراد والشركات).

## الملفات
| الملف | الغرض |
|---|---|
| `index.html` | التوثيق التفاعلي الكامل (يُفتح عبر خادم محلي) |
| `tokens/build_tokens.py` | **المصدر الوحيد** لكل القيم — عدّله ثم شغّله |
| `tokens/tokens.css` | متغيرات CSS + 4 أوضاع (light / dark-navy / dark-graphite / dark-midnight) |
| `tokens/tokens.json` | للـ Figma Tokens / Style Dictionary (يشمل تقرير التباين) |
| `tokens/tailwind.config.js` | سمة Tailwind |
| `tokens/flutter_theme.dart` | سمة Flutter للجوال |
| `components.css` | مكتبة المكوّنات (البادئة `.ap-`) |
| `docs.css` | تنسيق صفحة التوثيق فقط |
| `assets/fonts/` | Hacen Saudi Arabia (Regular = 400، XL = 800) |
| `assets/logo/` | نسخ شعار 2025 + نسخ معكوسة للخلفيات الداكنة |

## التشغيل
```bash
cd design-system && python3 -m http.server 8765
```
ثم افتح http://localhost:8765

```bash
python3 design-system/tokens/build_tokens.py
```
يعيد توليد كل ملفات الـ tokens ويطبع فحص التباين (WCAG AA).

## قواعد سريعة
- استخدم الـ tokens الدلالية (`--text-primary`, `--action-primary`) لا القيم المباشرة.
- ألوان الشعار الأصلية (500) للزخرفة فقط؛ النصوص والأزرار تستخدم 600/700.
- الخط: Hacen Saudi Arabia فقط. لا حركات (فتحة/ضمة/كسرة/سكون/تنوين) في نصوص الواجهة — الإصدار الحالي من الخط يكسر التفاف الأسطر عند جمعها مع الشدّة.
- الوضع الداكن الموصى به: `dark-navy`.

## معلّق
- ملفات SVG رسمية للنسخ البيضاء من الشعار (الحالية مولّدة آلياً من PNG).
- نسخة WOFF2 مرخّصة من الخط.
- صور حقيقية للقاعات والمدربين.
