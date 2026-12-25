🌐 **English** · [日本語](README.ja.md) · [한국어](README.ko.md) · [繁體中文](README.zh-TW.md) · [العربية](README.ar.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Nederlands](README.nl.md) · [Português (BR)](README.pt-BR.md)

# Photo Calorie Accuracy Guide & Mifflin-St Jeor Reference (EN / RU)

A transparent, practical breakdown of **how accurate AI photo calorie estimates really are**, why showing an honest calorie range beats fake single-number precision, and a CSV reference of hidden cooking calories.

> **Free browser tools & full guides (100% client-side, no account):**
> - **English:** [US Food & Drink Calorie Database (40 Meals)](https://porsi.okiapps.com/calories/) · [Photo Calorie Accuracy Guide](https://porsi.okiapps.com/guides/photo-calorie-accuracy/) · [Calorie & Macro Calculator](https://porsi.okiapps.com/calorie-calculator/) · [Daily Protein Calculator](https://porsi.okiapps.com/protein-calculator/) · [Calorie Deficit Calculator](https://porsi.okiapps.com/calorie-deficit-calculator/) · [Porsi vs MyFitnessPal vs Cal AI](https://porsi.okiapps.com/compare/)
> - **Русский:** [Погрешность оценки калорий по фото](https://porsi.okiapps.com/ru/guides/photo-calorie-accuracy/) · [Калькулятор калорий и БЖУ](https://porsi.okiapps.com/ru/calorie-calculator/) · [Калькулятор белка](https://porsi.okiapps.com/ru/protein-calculator/) · [Калькулятор дефицита](https://porsi.okiapps.com/ru/calorie-deficit-calculator/)
> - **More languages:** [日本語](https://porsi.okiapps.com/ja/) · [Español](https://porsi.okiapps.com/es-es/) · [Deutsch](https://porsi.okiapps.com/de-de/) · [Українська](https://porsi.okiapps.com/uk/) · [Português](https://porsi.okiapps.com/pt-br/) · [한국어](https://porsi.okiapps.com/ko/)
> - **Private iPhone app (honest calorie ranges, 3 free starter AI analyses, no account):** [Porsi on the App Store](https://apps.apple.com/app/id6792376563?pt=128875023&ct=github-porsi-en&mt=8) · [porsi.okiapps.com](https://porsi.okiapps.com/)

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

- База калорийности (40 популярных блюд и напитков США, EN): [porsi.okiapps.com/calories/](https://porsi.okiapps.com/calories/)
- Подробное руководство: [porsi.okiapps.com/ru/guides/photo-calorie-accuracy](https://porsi.okiapps.com/ru/guides/photo-calorie-accuracy/)
- Бесплатные браузерные калькуляторы: [Калории и БЖУ](https://porsi.okiapps.com/ru/calorie-calculator/) · [Норма белка](https://porsi.okiapps.com/ru/protein-calculator/) · [Дефицит калорий](https://porsi.okiapps.com/ru/calorie-deficit-calculator/)
- Сравнение: [Porsi против MyFitnessPal и Cal AI](https://porsi.okiapps.com/ru/compare/)
- Приложение для iPhone без регистрации: [Porsi в App Store](https://apps.apple.com/app/id6792376563?pt=128875023&ct=github-porsi-ru&mt=8)
- Все приложения студии: [OkiApps](https://okiapps.com/)
