🌐 [English](README.md) · **日本語** · [한국어](README.ko.md) · [繁體中文](README.zh-TW.md) · [العربية](README.ar.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Nederlands](README.nl.md) · [Português (BR)](README.pt-BR.md)

# 写真カロリー計算の精度ガイド & Mifflin-St Jeor 参照

AIによる写真カロリー推定の現実的な誤差範囲（±10〜45%）と、単一の数字より「誠実なカロリー幅」が役立つ理由をまとめた実践ガイド。油・ソース等の隠れカロリー一覧と計算スクリプト付き。

## 無料ブラウザツールと詳細ガイド
- [カロリーデータベース (16品)](https://porsi.okiapps.com/ja/calories/)
- [写真カロリー精度ガイド](https://porsi.okiapps.com/ja/guides/photo-calorie-accuracy/)
- [カロリー・PFC計算機](https://porsi.okiapps.com/ja/calorie-calculator/)
- [タンパク質計算機](https://porsi.okiapps.com/ja/protein-calculator/)
- [カロリー収支計算機](https://porsi.okiapps.com/ja/calorie-deficit-calculator/)

| 料理タイプ | 誤差の目安 | 主な誤差要因 |
| --- | --- | --- |
| 卵・果物・鶏胸肉など単体食材 | ±10–15% | 奥行き・皿サイズ |
| パスタ・丼・炒め物など家庭料理 | ±20–30% | 油・チーズ・タレ量 |
| 外食・カレー・ドレッシング付きサラダ | ±30–45% | 隠れバター・油 |
| スープ・スムージー・飲料 | ±25–40% | 生クリーム・砂糖量 |
| 栄養表示つき市販食品 | ±5% | 食べた割合のみ |

## iPhone アプリ
- **Porsi（登録不要、初回3回の無料AI分析つき、誠実なカロリー幅で記録）:** [App Store で開く](https://apps.apple.com/app/id6792376563?pt=128875023&ct=github-porsi-ja&mt=8) · [公式サイト](https://porsi.okiapps.com/) · [OkiApps 公式サイト](https://okiapps.com/)

## 収録ファイル
- `hidden-calories-reference.csv`
- `mifflin_st_jeor.py`

## 免責事項
本資料は一般的な情報提供のみを目的としており、医療・栄養指導ではありません。
