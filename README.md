# Android E2E Test Automation Portfolio

![android-e2e](https://github.com/im1793476-hash/android-e2e-portfolio/actions/workflows/e2e.yml/badge.svg)

Appium + pytest로 Android 앱의 핵심 UI 흐름을 검증하고, GitHub Actions에서 에뮬레이터를 띄워 **push마다, 그리고 매일 09:00(KST) 자동 실행**되는 모바일 리그레션 테스트 파이프라인입니다.

## 왜 만들었나

AI 서비스 품질 평가(LLM·RAG·AI Agent)를 해 오면서, 실제 서비스 품질은 매일 도는 리그레션 자동화가 받쳐줘야 한다고 느꼈습니다. 모바일 테스트 자동화를 직접 구성해 보려고 만든 프로젝트입니다.

## 기술 스택

| 영역 | 사용 기술 |
| --- | --- |
| 테스트 프레임워크 | Python, pytest, pytest-html |
| 모바일 자동화 | Appium 3/4, UiAutomator2 드라이버 |
| 실행 환경 | Android Emulator (로컬: API 37 / CI: API 30) |
| CI | GitHub Actions, reactivecircus/android-emulator-runner |
| 대상 앱 | Appium 공식 데모 앱 ApiDemos |

## 실행 구조

```mermaid
flowchart LR
    T[트리거<br/>push · 매일 09:00] --> P[pytest 테스트]
    P -->|HTTP| A[Appium 서버]
    A --> U[UiAutomator2]
    U --> E[Android 에뮬레이터]
    E -->|응답| P
    P --> R[HTML 리포트 · 실패 스크린샷]
```

## 폴더 구조

```
android-e2e-portfolio/
├── .github/workflows/e2e.yml   # CI: 에뮬레이터 실행 + 테스트 + 리포트 업로드
├── apps/ApiDemos-debug.apk     # 테스트 대상 앱
├── pages/                      # Page Object (화면별 요소와 동작)
│   ├── base_page.py            # 공통: 명시적 대기, 탭, 사라짐 확인
│   ├── home_page.py            # 첫 화면 → 각 화면으로 이동
│   ├── alert_dialogs_page.py
│   ├── controls_page.py
│   ├── views_page.py
│   └── preference_page.py
├── tests/
│   ├── conftest.py             # driver fixture, 실패 시 스크린샷 저장
│   ├── test_api_demos.py
│   └── test_views.py
├── pytest.ini
└── requirements.txt
```

## 테스트 시나리오

| 테스트 | 검증 내용 |
| --- | --- |
| test_views_menu_opens | Views 메뉴 진입 시 하위 목록이 표시된다 |
| test_alert_dialog_shows_title | 버튼을 누르면 알림 팝업이 뜬다 |
| test_alert_dialog_closes_on_ok | OK를 누르면 팝업이 닫힌다 |
| test_text_input | 입력한 텍스트가 입력창에 그대로 반영된다 |
| test_scroll_to_webview | 목록을 스크롤해 하단 항목을 찾을 수 있다 |
| test_checkbox_toggle | 체크박스를 누르면 상태가 바뀐다 |

## 설계 포인트

- **Page Object 패턴**: 요소 locator와 화면 동작을 `pages/`에 모으고, 테스트에는 검증 의도만 남겼습니다. 화면이 바뀌면 해당 Page 파일만 고치면 됩니다.
- **명시적 대기(WebDriverWait)**: 고정 대기 대신 요소가 나타나거나 클릭 가능해질 때까지만 기다려 flaky 테스트를 줄였습니다. implicit wait과 섞지 않았습니다.
- **실패 증거 수집**: 테스트가 실패하면 그 순간의 화면을 `screenshots/`에 자동 저장합니다.
- **리포트**: 실행마다 `report.html`을 만들고, CI에서는 Appium 로그와 함께 Artifact로 보관합니다.
- **리팩토링 검증**: Page Object로 구조를 바꾼 뒤 같은 6개 시나리오로 동작이 그대로인지 확인했습니다.

## 로컬 실행

```powershell
npm i -g appium
appium driver install uiautomator2
python -m pip install -r requirements.txt

# 터미널 1
appium

# 터미널 2 (에뮬레이터 emulator-5554 실행 상태)
python -m pytest
```

## 구축하며 해결한 문제

| 문제 | 원인 | 해결 |
| --- | --- | --- |
| SDK·에뮬레이터 경로 오류 경고 | Windows 사용자 폴더명에 한글 포함 | SDK와 AVD를 영문 경로로 지정 |
| `No module named 'appium'` | Python 2개 설치, pip와 실행 Python 불일치 | `python -m pip`으로 실행 중인 Python에 설치 |
| APK 서명 검증 실패 | 로컬 서명 검증 도구 미구성 | `appium:noSign` capability로 우회 (데모 앱 한정) |

## 한계와 다음 단계

- [ ] 로컬 서명 검증 환경을 구성하고 `noSign` 우회 제거
- [ ] 여러 API 레벨 매트릭스 실행
- [ ] LLM으로 테스트 케이스 초안 생성 → 검증 후 리그레션 스위트에 편입하는 흐름 실험
- [ ] iOS(XCUITest) 확장