🌐 [English](README.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **繁體中文** · [العربية](README.ar.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Nederlands](README.nl.md) · [Português (BR)](README.pt-BR.md)

# 照片熱量計算準確度指南與 Mifflin-St Jeor 參考

說明 AI 拍照估算熱量的真實誤差範圍（±10–45%），以及為何誠實的熱量區間比假精準單一數字更可靠。內附隱藏熱量 CSV 表與計算腳本。

## 免費瀏覽器工具與完整指南
- [台灣・香港美食熱量庫 (16道)](https://porsi.okiapps.com/zh-hant/calories/)
- [照片熱量誤差指南 (EN)](https://porsi.okiapps.com/guides/photo-calorie-accuracy/)
- [熱量與三大營養素計算機 (EN)](https://porsi.okiapps.com/calorie-calculator/)
- [每日蛋白質計算機 (EN)](https://porsi.okiapps.com/protein-calculator/)
- [熱量赤字計算機 (EN)](https://porsi.okiapps.com/calorie-deficit-calculator/)

| 餐點類型 | 常見誤差範圍 | 主要誤差來源 |
| --- | --- | --- |
| 單純原型食材（蛋、水果、雞胸肉） | ±10–15% | 份量深度與餐盤大小 |
| 家常混合餐點（義大利麵、蓋飯、熱炒） | ±20–30% | 烹調油、起司與醬汁比例 |
| 外食與外帶（咖哩、漢堡、沙拉醬） | ±30–45% | 隱藏奶油、油脂與醬料 |
| 湯品、果昔與不透明飲品 | ±25–40% | 鮮奶油、糖分與實際容量 |
| 附營養標示的包裝食品 | ±5% | 僅差實際食用比例 |

## iPhone 應用程式
- **Porsi（免帳號、含 3 次完整免費 AI 分析、誠實熱量區間）:** [前往 App Store](https://apps.apple.com/app/id6792376563?pt=128875023&ct=github-porsi-zh-tw&mt=8) · [官方網站](https://porsi.okiapps.com/) · [OkiApps 官方網站](https://okiapps.com/)

## 內容檔案
- `hidden-calories-reference.csv`
- `mifflin_st_jeor.py`

## 免責聲明
僅供日常資訊參考，並非醫療或臨床營養建議。
