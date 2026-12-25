🌐 [English](README.md) · [日本語](README.ja.md) · **한국어** · [繁體中文](README.zh-TW.md) · [العربية](README.ar.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Nederlands](README.nl.md) · [Português (BR)](README.pt-BR.md)

# 사진 칼로리 계산 정확도 가이드 & Mifflin-St Jeor 참고

AI 음식 사진 칼로리 추정의 현실적인 오차 범위(±10~45%)와 단일 숫자보다 정직한 칼로리 범위가 유리한 이유를 정리했습니다. 숨은 칼로리 CSV와 계산 스크립트를 포함합니다.

## 무료 브라우저 도구 및 가이드
- [칼로리 검색 (16개 대표 음식)](https://porsi.okiapps.com/ko/calories/)
- [사진 칼로리 정확도 가이드](https://porsi.okiapps.com/ko/guides/photo-calorie-accuracy/)
- [칼로리·탄단지 계산기](https://porsi.okiapps.com/ko/calorie-calculator/)
- [단백질 계산기](https://porsi.okiapps.com/ko/protein-calculator/)
- [칼로리 적자 계산기](https://porsi.okiapps.com/ko/calorie-deficit-calculator/)

| 식사 유형 | 일반 오차 범위 | 주요 원인 |
| --- | --- | --- |
| 계란·과일·닭가슴살 등 단순 식단 | ±10–15% | 접시 크기와 깊이 |
| 파스타·덮밥·볶음 등 가정식 | ±20–30% | 기름·치즈·소스 비율 |
| 외식·커리·버거·드레싱 샐러드 | ±30–45% | 숨은 버터·유지류 |
| 국·스무디·음료 | ±25–40% | 크림·설탕·용량 불확실 |
| 영양성분표가 있는 포장식품 | ±5% | 섭취 비율만 변동 |

## iPhone 앱
- **Porsi (계정 불필요, 무료 AI 분석 3회 시작, 정직한 칼로리 범위 제공):** [App Store에서 열기](https://apps.apple.com/app/id6792376563?pt=128875023&ct=github-porsi-ko&mt=8) · [공식 사이트](https://porsi.okiapps.com/) · [OkiApps 공식 사이트](https://okiapps.com/)

## 포함된 파일
- `hidden-calories-reference.csv`
- `mifflin_st_jeor.py`

## 면책 조항
정보 제공 목적의 참고 자료이며 의학적·영양학적 진단을 대체하지 않습니다.
