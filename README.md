# Photo Calorie Accuracy Guide & Mifflin-St Jeor Reference (EN / RU)

A transparent, practical breakdown of **how accurate AI photo calorie estimates really are**, why showing an honest calorie range beats fake single-number precision, and a CSV reference of hidden cooking calories.

> **Interactive tools & full guide:**
> - English: [Photo Calorie Accuracy Guide](https://porsi.pages.dev/guides/photo-calorie-accuracy/) · [Free Calorie & Macro Calculator](https://porsi.pages.dev/calorie-calculator/)
> - Русский: [Погрешность оценки калорий по фото](https://porsi.pages.dev/ru/guides/photo-calorie-accuracy/) · [Калькулятор калорий и БЖУ](https://porsi.pages.dev/ru/calorie-calculator/)
> - Private iPhone app (honest calorie ranges, no account): [Porsi on the App Store](https://apps.apple.com/app/id6792376563)

## Typical Error Range by Meal Type
| Meal Type | Typical Error Range | Main Source of Error |
|---|---|---|
| Simple separated foods (eggs, fruit, grilled chicken + rice) | ±10–15% | Portion depth & plate size |
| Home-cooked mixed meals (pasta, bowls, stir-fry) | ±20–30% | Cooking oil, cheese, sauce ratio |
| Restaurant & takeout dishes (curries, burgers, dressed salads) | ±30–45% | Hidden butter, oil, dressings |
| Soups, smoothies, and opaque drinks | ±25–40% | Cream, sugar, unknown volume |
| Packaged foods with nutrition label / barcode | ±5% (or exact) | Portion fraction only |

## What is inside
- `hidden-calories-reference.csv` — common calorie-dense additions invisible to a camera (oils, butter, sauces, dressings, syrups).
- `mifflin_st_jeor.py` — standalone Python reference implementation of the Mifflin-St Jeor (1990) BMR/TDEE formula with an honest ±10% daily target range.

## Disclaimer
Informational reference only. Not medical or dietary advice.

---

# Погрешность оценки калорий по фото и справочник скрытых калорий

Честный разбор точности оценки еды по фото: почему коридор калорий полезнее ложной точности до 1 ккал, таблица скрытых добавок (`hidden-calories-reference.csv`) и открытый скрипт расчёта нормы по формуле Миффлина-Сан Жеора (`mifflin_st_jeor.py`).

- Подробное руководство: [porsi.pages.dev/ru/guides/photo-calorie-accuracy](https://porsi.pages.dev/ru/guides/photo-calorie-accuracy/)
- Бесплатный калькулятор калорий и БЖУ: [porsi.pages.dev/ru/calorie-calculator](https://porsi.pages.dev/ru/calorie-calculator/)
- Приложение для iPhone без регистрации: [Porsi в App Store](https://apps.apple.com/app/id6792376563)
