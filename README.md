Last updated: 2026-12-05

# مكتبة django_render_block للغة APL

مكتبة render_block للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `render_block`.

## التثبيت

```
عمار مكتبة تحميل django_render_block
```

أو من داخل مشروعك:

```apl
استورد render_block
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `render_block`، فلازم تكون متسطبة:

```
pip install django-render-block
```

## الكلمات اللي بتضيفها

**7 عنصراً عربياً** (الدوال: 6، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريندير_بلوك_أساس_ريندير_بلوك` | `render_block.base.render_block` | دالة |
| `ريندير_بلوك_أساس_ريندير_بلوك_إلى_نص` | `render_block.base.render_block_to_string` | دالة |
| `ريندير_بلوك_جينجا_2_جينجا_2_ريندير_بلوك` | `render_block.jinja2.jinja2_render_block` | دالة |
| `ريندير_بلوك_دجانجو_دجانجو_ريندير_بلوك` | `render_block.django.django_render_block` | دالة |
| `ريندير_بلوك_يكسيبتيونس_بلوك_نوت_فاوند` | `render_block.exceptions.BlockNotFound` | دالة |
| `ريندير_بلوك_يكسيبتيونس_ونسوبورتيد_ينجين` | `render_block.exceptions.UnsupportedEngine` | دالة |
| `ريندير_بلوك_دجانجو_BLOCK_كونتيكست_KEY` | `render_block.django.BLOCK_CONTEXT_KEY` | ثابت |
