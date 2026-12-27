# 기동전사 건담 일년전쟁 PS2 한글패치

PS2 일본판 **機動戦士ガンダム 一年戦争 (SLPS-25478)**용 비공식 한국어 패치입니다. 메뉴·브리핑·임무 안내·기체 이름 등 그림으로 된 글자를 다시 그리고, 동영상 46편에 한글 자막을 넣었습니다. PCSX2용 **16:9 와이드 패치**를 함께 제공합니다. 현재 배포판은 **v1.0 (2026-12-27)**입니다.

[패치 다운로드](https://github.com/snake759494/gundam-one-year-war-ps2-korean-patch/releases/latest) · [16:9 와이드 패치](#169-와이드-패치-pcsx2) · [기술 설명](docs/TECHNICAL.md) · [재빌드](docs/BUILD.md) · [변경 기록](CHANGELOG.md) · [권리 안내](RIGHTS.md)

릴리즈 첨부 파일은 한글패치 **Gundam_One_Year_War_PS2_KO_v1.0.xdelta**와 와이드 패치 **SLPS-25478_8AD46A5B.pnach**입니다. 원본 및 완성 이미지, 추출한 게임 파일, 글꼴 파일, 외부 실행 파일은 포함하지 않습니다.

![타이틀](docs/images/01_title.jpg)

## 게임 소개 및 대상 버전

2005년 4월 7일 일본에서 반다이가 발매하고 남코가 개발한 PS2용 액션 게임입니다. 애니메이션 기동전사 건담의 일년전쟁을 아무로 레이의 시점에서 따라가며, 사이드 7에서 건담에 처음 오르는 순간부터 아 바오아 쿠 결전과 탈출까지 28개 스테이지로 구성되어 있습니다. 스테이지 사이에는 애니메이션 동영상이 이야기를 이어 줍니다.

## 적용할 원본

| 확인 대상 | 값 |
| --- | --- |
| 원본 파일 | `Kidou Senshi Gundam - Ichinen Sensou (Japan).iso` |
| 원본 크기 | 4,598,824,960 바이트 |
| 원본 MD5 | `091b8f6ed0f45507d733925064c9ce9a` |
| 원본 SHA-256 | `2eac2af3c78b745e3ac7aaf3c51d53056c32d4870bed2ed2b52ee5b7e00f3dc0` |
| xdelta 크기 | 946,395,018 바이트 |
| xdelta SHA-256 | `671504a75d79608f7b4da6b3acc635437d266f66077f37cfe4159dc5bdd9bdc3` |
| 결과 크기 | 4,598,824,960 바이트 |
| 결과 MD5 | `d1da47cf79b509008f9108399b4c752d` |
| 결과 SHA-256 | `5b0a94782bc4e6fba14d919bea88ec9027f88082b8d564458f5a5aeedb514621` |

원본 게임 파일은 사용자가 별도로 준비해야 합니다. 다른 패치가 적용된 이미지에 덧씌우지 말고 항상 위 원본에 적용하세요. CHD·CSO 등으로 압축한 이미지에는 적용되지 않으니 ISO로 풀어서 준비해야 합니다.

## 패치 적용 방법

1. 릴리즈에서 `Gundam_One_Year_War_PS2_KO_v1.0.xdelta`를 받습니다(약 946MB).
2. xdeltaUI의 **Apply Patch** 탭에서 **Patch**에 xdelta 파일, **Source File**에 원본 ISO, **Output File**에 새 이름(예: `Kidou Senshi Gundam - Ichinen Sensou (Korean).iso`)을 지정하고 **Patch**를 누릅니다.
3. 결과 ISO의 해시를 위 표와 비교한 뒤 PCSX2에서 엽니다.

명령줄에서는 다음과 같이 적용합니다.

```powershell
.\xdelta3.exe -d -s '.\Kidou Senshi Gundam - Ichinen Sensou (Japan).iso' '.\Gundam_One_Year_War_PS2_KO_v1.0.xdelta' '.\Kidou Senshi Gundam - Ichinen Sensou (Korean).iso'
```

원본·패치·결과 해시를 자동 검사하는 도구도 있습니다(Python 3 필요).

```powershell
python tools/apply_release.py --xdelta '.\xdelta3.exe' --source '.\Kidou Senshi Gundam - Ichinen Sensou (Japan).iso' --patch '.\Gundam_One_Year_War_PS2_KO_v1.0.xdelta' --output '.\Kidou Senshi Gundam - Ichinen Sensou (Korean).iso'
```

실행 파일은 바꾸지 않아 게임 CRC(`8AD46A5B`)가 원본과 같고, 일본판에서 저장한 메모리 카드 데이터의 형식도 그대로입니다. 원본에서 만든 상태저장(세이브 스테이트)은 쓰지 마세요.

## 16:9 와이드 패치 (PCSX2)

이 게임에는 와이드 화면 설정이 없습니다. **Arapapa**가 만들어 공개한 와이드 패치를 바탕으로, 한글판에서 확인하며 **결함을 보완한 파일**을 함께 넣었습니다. 쓰지 않아도 한글패치는 그대로 작동합니다.

- 전투와 게임 화면 연출은 **좌우 시야가 넓어지고** 기체 비율이 그대로 유지됩니다.
- 공개된 패치에서는 바닷속의 푸른 막과 강·바다의 수면이 화면 가운데에만 그려지고 양옆이 비어 보였습니다. 동봉한 파일은 화면 끝까지 그려집니다.
- 메뉴·브리핑·전투 화면의 계기판과 동영상은 가로로 늘어나 화면을 채웁니다. 동영상은 PCSX2 설정의 **FMV 화면 비율**을 4:3으로 두면 원래 비율로 나옵니다.
- PCSX2에 들어 있는 패치는 보완하기 전의 것입니다. 이름이 같아서, 동봉한 파일을 `patches` 폴더에 넣으면 보완한 쪽이 쓰입니다.

1. `SLPS-25478_8AD46A5B.pnach`를 PCSX2의 `patches` 폴더에 넣습니다. 파일 이름은 바꾸지 마세요. 폴더는 PCSX2 메뉴 **도구 → 데이터 폴더 열기**로 찾을 수 있고, 설치판은 보통 `문서\PCSX2\patches`, 포터블판은 PCSX2 폴더 안의 `patches`입니다.
2. PCSX2 게임 목록에서 게임을 오른쪽 클릭 → **속성 → 패치**에서 **Widescreen 16:9**를 켭니다.
3. 게임을 완전히 종료한 뒤 다시 실행합니다. 화면 비율은 패치가 자동으로 16:9로 바꿉니다.

| 원래 화면 (4:3) | 와이드 패치 (16:9) |
| --- | --- |
| ![4:3](docs/images/06_play.jpg) | ![16:9](docs/images/11_play_wide.jpg) |
| ![4:3](docs/images/04_briefing.jpg) | ![16:9](docs/images/12_briefing_wide.jpg) |
| ![4:3](docs/images/02_menu.jpg) | ![16:9](docs/images/13_menu_wide.jpg) |

- **패치 탭에 항목이 없을 때:** 게임 속성의 CRC가 `8AD46A5B`인지, 파일이 `patches` 폴더 바로 아래에 있는지 확인하세요.

## 작업 내용과 범위

| 구분 | 내용 |
| --- | --- |
| 그림 글자 | 메뉴 안내·브리핑·임무 정보·미션 타이틀·기체 이름·성우 명단·스태프롤 등 609종, 1,089곳 |
| 동영상 | 47편 가운데 대사가 있는 46편에 한글 자막 667개 |
| 로고 | 원본 그대로 두고 작은 한글 제목 추가 |
| 와이드 | PCSX2용 16:9 패치 |
| 그대로 둔 것 | 원본에서도 영문인 메뉴와 전투 화면 표시, 메모리 카드 관리 화면의 저장 제목(본체 글꼴에 한글이 없음) |
| 자막이 없는 것 | 전투·브리핑 중의 무전 음성, 엔딩의 게임 화면 연출 음성(원본에도 자막이 없음) |

모든 문장을 기계 번역 없이 직접 번역했습니다.

## 스크린샷

| | |
| --- | --- |
| ![모드 선택](docs/images/02_menu.jpg) | ![동영상 자막](docs/images/03_movie.jpg) |
| ![작전 브리핑](docs/images/04_briefing.jpg) | ![미션 타이틀](docs/images/05_mission.jpg) |
| ![전투](docs/images/06_play.jpg) | ![프리 미션](docs/images/07_free.jpg) |
| ![무비 플레이어](docs/images/08_archive.jpg) | ![모델 뷰어](docs/images/09_model.jpg) |
| ![옵션](docs/images/10_option.jpg) | |

## 검증 범위와 제한

- 원본과 한글판 ISO를 처음부터 끝까지 대조해, 바꾸기로 한 파일 밖의 자료가 그대로인지 확인.
- 28개 스테이지를 치트로 골라 들어가 동영상을 끝까지 재생하고 브리핑·미션 타이틀·전투·결과 화면을 확인.
- 28스테이지 클리어 뒤의 엔딩 영상, 스태프롤, 타이틀 복귀, 세이브와 메모리 카드 포맷 안내 확인.
- 옵션, 훈련 모드의 앞부분, 일시정지, 프리 미션, 전적, 모델 뷰어 목록, 무비·뮤직 플레이어 목록 확인.
- 와이드 패치(보완하기 전)를 켠 상태로 28개 스테이지의 브리핑과 전투 화면을 다시 확인.
- 임무 실패 화면과, 와이드 패치를 켠 상태의 타이틀·메뉴 화면 확인.
- 보완한 와이드 패치는 바닷속·강이 나오는 17·18스테이지를 포함한 8개 스테이지에서 다시 확인.
- 훈련 모드 뒷부분의 안내 문구와 일부 짧은 영상은 게임 안에서 보지 못하고 완성된 그림과 영상 파일로만 확인.

**치트로 건너뛰며 본 것이라 처음부터 엔딩까지 정상적으로 이어서 플레이하지는 않았고, PS2 실기에서는 확인하지 못했습니다.** 오류 제보에는 패치 버전, PCSX2 버전, 화면과 재현 순서를 적어 주세요. 게임 이미지나 추출 파일은 첨부하지 마세요.

## 저장소 구성 및 권리

- `translation/`: 한국어 번역(그림 글자, 동영상 자막)
- `tools/`: 제작 도구와 패치 적용(`apply_release.py`)
- `patches/`: PCSX2용 16:9 와이드 패치
- `docs/`, `validation/`, `LICENSES/`: 문서, 해시 기록, 글꼴 라이선스

이 프로젝트는 공식 한국어판이 아니며 권리자의 지원·승인을 뜻하지 않습니다. [글꼴 출처](docs/FONT_CREDITS.md)와 [권리 안내](RIGHTS.md)를 참고하세요.
