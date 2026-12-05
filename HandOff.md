# HandOff — 신탄진·대덕 권역 CS2 재현

- **최종 갱신**: 2026-12-05 16:09 (KST)
- **PC**: `DESKTOP-J110M5R`
- **작성자**: Codex (CitiesSimulator)
- **목표**: 대전 신탄진~대덕테크노밸리~전민·문지 권역(약 9×10 km)을 Cities: Skylines II(맵 14.336 km, 1:1)에서 위성 사진 수준으로 재현한다. 에셋을 늘리기 전에 엑슬루 주변 1 km²를 게임 안에서 끝까지 완성해 스케일·성능·부족한 에셋을 확인한다.
- **기록 규칙**: 이 문서를 수정하면 [`HandOff_HISTORY.md`](HandOff_HISTORY.md) 맨 아래에 한 줄(날짜 · 작성자@PC · 구분 · 섹션 · 요약)을 추가하며 기존 줄은 고치지 않는다. 확인하지 않은 사실은 `미확인`, 게임 안에서 보지 않은 결과는 `인게임 미확인`으로 적는다. 이전 작업 중 PC 이름이 남지 않은 항목은 `PC 미기록`으로 둔다.

---

## 1. 작업한 내용 (완료)

### 1.1 완료 현황 요약

| 구분 | 항목 | 최종 날짜 | PC | 작성자 | 커밋 | 인게임 확인 | 위치 |
|---|---|---|---|---|---|---|---|
| 맵 | 위성 오버레이·차선 가이드·맵 구축 모드 | 2026-11-21 | PC 미기록 | Codex · Hyeonsu99 | `04f6341`, `0ff57fa` | 인게임 미확인 | `maps/sintanjin_jeonmin/` |
| 에셋 | 엑슬루타워 12개 동 | 2026-12-02 | SIMSREALITY | Antigravity Gemini 4 Neon | `57d2cee`, `446911d` | 인게임 미확인 | `cs2-kit/projects/exllu-101`~`112` |
| 에셋 | 파란 지붕 공장 4종 | 2026-12-02 | SIMSREALITY | Antigravity Gemini 4 Neon | `57d2cee`, `446911d` | 인게임 미확인 | `cs2-kit/projects/blue-factory/` |
| 에셋 | 신탄진IC 톨게이트 | 2026-12-02 | SIMSREALITY | Antigravity Gemini 4 Neon | `57d2cee` | 부분 확인 (11-24 차량 통과, 수정본·도로 연결·야간 미확인) | `cs2-kit/projects/sintanjin-tollgate/` |
| 에셋 | 석봉동 행정복지센터 | 2026-12-02 | SIMSREALITY | Antigravity Gemini 4 Neon | `57d2cee` | 인게임 미확인 (남은 확인 있음) | `cs2-kit/projects/seokbong-welfare-center/` |
| 에셋 | 고속도로 소품 7종 | 2026-11-18 | PC 미기록 | Claude Opus 5.5 · Antigravity | `bfb3800`, `81e2c79` | 인게임 미확인 | `cs2-kit/projects/highway-props/` |
| 에셋 | 신탄진형 단독주택 8종 (01~04 + 변형 01B·01C·02B·03B) | 2026-12-02 | SIMSREALITY | Antigravity Gemini 4 Neon | `5481768`, `57d2cee` | 인게임 미확인 (01~04 11-28 검증 후 수정·신규) | `cs2-kit/projects/korean-detached/` |
| 에셋 | 신탄진형 다세대 빌라 4종 (A01~D01) | 2026-12-02 | SIMSREALITY | Antigravity Gemini 4 Neon | `57d2cee`, `9c16f07` | 인게임 미확인 (B01 11-24 검증 후 수정) | `cs2-kit/projects/korean-villa/` |
| 에셋 | 한국형 근린상가 01 | 2026-12-02 | SIMSREALITY | Antigravity Gemini 4 Neon | `57d2cee`, `067c5d8` | 인게임 미확인 (11-24 검증 후 수정) | `cs2-kit/projects/korean-neighborhood-shop/` |
| 모드·UI | 한국형 저밀도 구역 아이콘 (`KR_LowResidential.svg` · 호스트 모드) | 2026-11-29 | PC 미기록 | Claude Opus 5.5 | `ec77910` | 구역 표시 성공, 새 아이콘 미확인 | `cs2-kit/projects/korean-detached/icons/` |
| 조사 | 전 에셋 38종 낮 발광 점검 보고서 (안전 12 · 주의 11 · 조치 권장 15 → 전부 반영) | 2026-12-02 | SIMSREALITY | Antigravity Gemini 4 Neon | `5481768`, `57d2cee` | 해당 없음 | `reports/daytime_emissive_audit.md` |
| 조사 | 새여울 로드뷰 분석 (23지점 · 2026-10-06 촬영 46장) 및 후속 개선안 | 2026-12-02 | SIMSREALITY | Antigravity Gemini 4 Neon | `24cc781` | 해당 없음 | `reports/saeyeoul_streetview_improvement_plan.md` |
| 도구 | 로컬 키트 확장 `kitext` · 알베도 검사 | 2026-11-19 | PC 미기록 | Claude Opus 5.5 | `1e1d0ce` | 해당 없음 | `cs2-kit/local/kitext.py`, `tools/albedo_check.py` |
| 도구 | 에셋 뷰어 (`run.bat`) | 2026-11-22 | PC 미기록 | Claude Opus 5.5 · Codex | `edae97c` | 사용 중 | `asset-viewer/` |

- 2026-12-02 수정분(`5481768`, `57d2cee`)은 전 프로젝트 `final`·`review` PASS, `cs2-import` 및 에셋 뷰어 동기화까지 완료했다.

### 1.2 인게임 사용자 검증 이력과 알려진 한계

**2026-11-24 인게임 검증** (`5261abb`, PC 미기록, Codex 기록)
- 근린상가 01(`SintanjinCornerShop01`): 인게임 디테일 부족과 과발광 지적 → 11-28 보강 및 12-02 낮 발광 제거 반영.
- 빌라 B01(`SintanjinVillaB01`): 전반 품질 호평, 긴 출입구를 주차장 쪽 뒤로 이동 요청 → 11-28 반영.
- 단독주택 01·02: 전반 품질 및 외벽 텍스처 디테일 부족 지적, 화분 제외 요청 → 11-28 반영.
- 신탄진IC 톨게이트: 인게임 차량 통과 확인.
- 공통: 문 품질 아쉬움 지적 → 11-28 빌라 공용 문 헬퍼·단독 통짝 방화문 개선.

**2026-11-28 인게임 검증 — 단독주택 성장 테스트** (`df0d331`·`ec77910`·`1a910da`, PC 미기록, Claude Opus 5.5 기록)
- 단독주택 01~03: 중·근거리 지붕 능선·처마 흰 점선 반짝임, 02 평평한 주황 지붕, 01 현관·테라스 측면 향함, 03 외부계단 과도한 흰색·밋밋함, 04 간판 낮 과발광·옥상 밋밋함 지적 → 11-29 수정 반영.
- 한국형 저밀도 구역(`KR_LowResidential`): 인게임 구역 표시 성공. 아이콘을 바닐라 저밀도 주거 문법으로 재제작(`icons/make_icon.py`)하고 `SintanjinMapBuilder`가 모드 폴더 `Icons/`를 `coui://sintanjin/`으로 노출하도록 연동했다. 로컬 프리팹 `ImportedData/KR_LowResidential/KR_LowResidential.Prefab`의 `UIObject.m_Icon`을 `Media/Game/Icons/ZoneNAResidentialLow.svg` → `coui://sintanjin/KR_LowResidential.svg`로 교체(원본 `LocalLow/.../Cities Skylines II/_backup/`, `ThemeObject` GUID `6f24f89d…` 유지). 아이콘이 비면 `Player.log`에서 `coui://sintanjin/` 등록 줄을 확인한다.

**알려진 한계 (2026-11-29 사용자 결정, `5ffc515`)**
로드맵 작업 항목에 넣지 않고 한계로만 남긴다.
- **문 품질**: 공용 문 헬퍼(빌라)·통짝 방화문(단독)으로 개선했으나 CS2 시점·LOD에서 디테일 한계가 남는다.
- **단독주택 외벽 텍스처 디테일**: 벽돌 3변형·노멀·줄눈 홈으로 보강했으나 근거리 디테일 한계가 남는다.
- **화분**: 모델링하지 않는다.

### 1.3 폐기 기록

- **1970~90년대풍 한국형 주택 4종 (`korean-lowrise`)**: 2026-11-19 삭제(`d2f7dc7`, PC 미기록, Claude Opus 5.5). "너무 올드하고 모델링이 어색하다"는 사용자 판단으로 폐기했다. 코드 열람은 `git show 748f6a5:cs2-kit/projects/korean-lowrise/house_core.py`. 여기서 나온 지적 25건은 `reports/korean_housing_lessons.md`로 정리해 새 단독·빌라에 적용한다.

### 1.4 맵 범위 확정

2026-12-05 사용자 결정으로 북단 금강교 `36.4585°N`부터 남단 둔산 `36.3295°N`까지 현행 1:1 범위(14.336 × 14.336 km)를 확정했다. `origin/main`의 `7949bac`에 있는 아래 높이맵 두 파일을 확정본으로 채택했다.

- [표준 16비트 높이맵](maps/sintanjin/heightmap_cs2_4096_std.png)
- [정규화 16비트 높이맵](maps/sintanjin/heightmap_cs2_4096_normalized.png)

---

## 2. 작업할 내용 (미완료 · 대기)

### 2.1 사용자 결정 대기

1. **석봉동 행정복지센터 북측동 3층 띠 색**: `brown_panel` 유지 vs 준공 사진의 짙은 회색 변경 여부. (추가 확인 항목: 남동 표지석 구성, 계단·국기게양대·전실 추정 치수)

### 2.2 인게임 확인 대기

- **최신 수정분 전 에셋 재가져오기**: `5481768`·`57d2cee` 반영분(단독 변형 4종 `01B·01C·02B·03B`, 낮 발광 수정 10개 프로젝트 18종 — 근린상가 01, 빌라 A01~D01, 단독 01~03, 파란 지붕 공장 4종, 석봉센터, 톨게이트, 엑슬루 105~108). 엑슬루 107·108동 옛 버전(92,660 tris)을 이미 넣었다면 반드시 교체한다. 게임을 끄고 `ImportedData` 캐시를 지운 뒤 `cs2-import/<에셋>` 폴더 하나만 선택해 가져온다.
- **한국형 저밀도 구역 탭 아이콘**: `coui://sintanjin/KR_LowResidential.svg` 정상 표시 여부.
- **다세대 빌라**: C01·D01 유리 깜빡임·야간·LOD 전환, B01 필로티 안쪽 검은 벽 및 후면 벽 공동현관 이동 결과.
- **근린상가 01**: 상업 Growable 등록·입주·야간 조명·LOD 전환 (현재 레벨 1~5 세트 미제작).
- **야간 조명 공통**: 석봉 실내 창, 공장 난백색 창(`×0.55`), 톨게이트 부스·차로 신호, 엑슬루 창, 단독·빌라·상가 실내 창.
- **알파 컷아웃**: 빗물 자국 등 투명 칠 면이 게임 셰이더에서 정상적으로 뚫리는지.
- **신탄진IC 톨게이트**: 도로 연결 및 배치 방법(`Building` 프리셋 + Anarchy).
- **품질 벤치마크**: uzacha 에셋과 같은 시간대·카메라로 나란히 비교(`reports/detail_gap_analysis.md`의 남은 P1·P2 판단 근거).
- **한국 주거 구역 등록 방식 검증**: `reports/korean_lowrise_zone_guide.md`(독립 ZonePrefab, 레벨 1~5 × lot 세트).

### 2.3 에셋·맵 작업 대기 목록 (우선순위 순)

| 순위 | 작업 항목 | 착수 여부 | 막혀 있는 이유 / 선행 조건 | 참고 |
|---|---|---|---|---|
| 1 | 맵 범위·1:1 높이맵 확정 | 완료 | 2026-12-05 사용자 결정으로 현행 경계와 기존 높이맵 채택 | [1.4절](#14-맵-범위-확정) |
| 2 | 최신 수정 에셋 인게임 확인 및 파일럿 1 km² 검증 | 미착수 | 인게임 확인 대기 (2.2절) | `reports/detail_gap_analysis.md` |
| 3 | 새여울 1단계 — 생활밀착형 근린상가 `SaeyeoulShop02~04` (`02·03` 우선) | 미착수 | 사용자 착수 지시 대기. 165574의 층별 간판 배치와 네 간판 팩의 배열을 새여울 실사에 맞춰 재설계 | 2.4절 |
| 4 | 새여울 2단계 — 신규 다세대 빌라 4종 `SaeyeoulVillaE01~H01` | 미착수 | 사용자 착수 지시 대기. 153146의 저층 주거 디테일을 참고하고 필지·층수·매스는 새여울 기준 | 2.4절 |
| 5 | 새여울 3단계 — 신규 단독 `SaeyeoulHouse05~07` + 기존 단독(`01~04`·변형) 경량 보강 | 미착수 | 사용자 착수 지시 대기. 153146의 지붕·출입부 차이를 참고하고 개량·증축 및 보강은 새여울 기준 | 2.4절 |
| 6 | 랜드마크 에셋 (신탄진역, 한국타이어·KT&G 공장, 엑스포아파트 대표 동, 관평동 단지, 대학 본관, 신탄진휴게소) | 미착수 | 파일럿 검증 및 구역 순서. 직접 맞는 비교 팩이 없어 실사진·부지 치수 기준으로 제작 | 2.5절, [로드맵](docs/asset_roadmap.md#순위-6-랜드마크) |
| 7 | 범용 에셋·소품 (대학·R&D 커튼월, 지식산업센터, 한국학교, 골목 전봇대·전선·한글 데칼, 범용 광고판·입체 간판, 큰 신도시형 상가, 저층 주택, 기존 빌라 A~D 변형, 구역 건물 레벨 1~5 세트) | 미착수 | 후순위 대기. 상가·저층 주택·간판은 팩별 외관 참고, 골목 전봇대·전선과 데칼은 현장 기준 | [로드맵](docs/asset_roadmap.md#중기-12개월) |

3~7번은 모두 자체 제작 범위에 둔다. 우선순위로 착수 시점을 정하며, 기존 수선과 새여울 작업 번호·수량을 유지한다. [공개 참고 모드 6종](docs/asset_roadmap.md#paradox-mods-공개-참고-자료).

### 2.4 새여울 후속 제작 확정 방향 (2026-12-02 확정 · 미착수)

신탄진동 새여울 커뮤니티센터 일대 로드뷰 23지점 46장 분석(`reports/saeyeoul_streetview_improvement_plan.md`)을 바탕으로 확정된 제작 사양이다. 3.3절에 따라 외부 간판·투광기 발광은 0(`emissive=None`), 야간은 절제한 실내 창 조명 위주로 잡는다. 넓은 유리면·유리 난간과 화분을 제외하고 모듈을 반복할 때도 필지별 색·매스·지붕을 변형한다.

- **1단계 · 생활밀착형 근린상가 (`SaeyeoulShop02~04`, `02·03` 우선)**
  - `02`: 2층 혼합 외장 + 좌측 계단실 반원 아치창.
  - `03`: 3층 세로 타일 + 2층 통샷시 복도 + 1층 3점포.
  - `04`: 3~4층 코너 먹자/PC방형.
  - `02`는 Overall Sign의 생활 업종과 상호 위계를 참고해 지역 가상 체육·음식 업종과 래핑·현수막을 배치한다. `03`은 Academy·Medical의 한글 상호/업종 표기와 광고판 팩의 가로·세로 배열을 참고해 2층 복도 띠와 1층 세 점포를 나눈다. `04`는 165574의 코너 간판 배치와 광고판 팩의 수직 리듬을 참고해 코너 양면에 먹자·PC방 그래픽을 나눠 배치한다. 세 동의 층수·창·외장은 위 로드뷰 형식을 따른다.
  - 데칼·시트지는 벽 또는 불투명 패널 위 그래픽, 현수막은 얇은 면과 필요한 거치대, 돌출 판·입체 글자는 깊이와 그림자가 읽히는 메시로 만든다. 가상 상호를 눈높이·사선에서 읽을 수 있게 대비와 자간을 잡고 가로·세로와 업종을 변형한다. 시트지는 창 개구부를 피해 `WIN_BLOCKED=0` 유지.
  - 단순 판은 수십~수백 tris, 입체 글자는 가까운 거리에서 필요한 곳만 메시로 만들고 LOD1에서 획·베벨을, LOD2에서 판과 색 띠로 단순화한다. 건물 공유 아틀라스 2048·LOD2 512를 우선하고 독립 입체 프롭은 1024·LOD2 512부터 검토한다. 기존 건물 예산 안에서 한 파사드에 반복 배치한 비용까지 계산한다. [간판 제작·예산 기준](docs/asset_roadmap.md#간판-제작-기준).
- **2단계 · 신규 다세대 빌라 4종 (`SaeyeoulVillaE01~H01`)**
  - `SaeyeoulVillaE01`: 80~90년대 4층 비필로티 장방형 연립(`3×2` 또는 `4×2`, 노후 크림/백색 미장·전면 통샷시 베란다·계단실 옥탑).
  - `SaeyeoulVillaF01`: 90~2000년대 초 백고벽돌 비필로티 개방 포치 다세대(`2×3` 또는 `3×2`, 옥상 기둥+장식 난간·노출 가스관/계량기 다발).
  - `SaeyeoulVillaG01`: 2000년대 분홍화강석 클래식 몰딩 반필로티 빌라(`2×3` 또는 `3×3`, 흑화강석 기단·삼각 페디먼트+아치 렉산 캐노피·배불뚝이 난간·3D 가상 건물명).
  - `SaeyeoulVillaH01`: 2010년대 후반 사선 포인트 현대형 빌라(`2×3` 또는 `3×3`, 흰 미장+저채도 남청/테라코타 사선 프레임·발코니 미니태양광).
  - 153146의 발코니·외부계단·대문에서 저층 주거의 깊이와 층별 차이를 참고한다. 공개 예시의 `2×2` 2층형과 다른 E01의 장방형 실루엣, F01의 개방 포치, G01의 반필로티, H01의 사선 프레임은 새여울 로드뷰로 잡는다.
- **3단계 · 단독주택 (신규 추가 + 기존 경량 보강 병행)**
  - 신규 `SaeyeoulHouse05~07` (`2×2` 주력): `05` 1층 지붕개량+선룸형, `06` 장식블록+2층 판넬증축형, `07` 통샷시 확장+차고 일체형.
  - 기존 `01~04`·변형(`01B·01C·02B·03B`) 경량 보강: 경사 태양광 패널 가대, 격자 방범창, 노출 가스관·보일러 연통, 스텐 대문·평슬래브 문주.
  - 153146의 좁은 필지와 출입부·지붕 차이를 참고한다. 새여울의 `2×2` 주력 필지, 05 지붕 개량, 06 판넬 증축, 07 차고 일체형을 각각 유지한다. 기존 단독은 현재 매스를 유지하고 생활 부속을 현장 근거에 맞춰 보강한다. 기존형 색·지붕·담장 변형 기준은 `2×2·2×3` 각 2~3안이다.

### 2.5 전체 단계별 계획

- **0단계 범위 확정 (완료)**: 2026-12-05 현행 범위와 1:1 높이맵을 확정했다. [1.4절](#14-맵-범위-확정) 참고.
- **1단계 뼈대**: 높이맵·자원맵 임포트, 금강·갑천 수원(`maps/sintanjin/MAP_GUIDE.md`) → 위성 오버레이 트레이싱 → 광역 교통축(경부고속도로, 신탄진IC, 회덕JC, 호남고속도로지선, 북대전IC, 경부선·고속선, 철도차량정비단, 국도 17호선) → 간선도로·산업단지 격자.
- **2단계 파일럿 신탄진 1 km²**: 사용자가 엑슬루·역·주변 상가·빌라의 스케일·프레임·배치와 부족 에셋을 확인한다. 역의 이질감이 크면 자체 `신탄진역` 제작을 앞당긴다.
- **3단계 에셋 제작**: 2.3절 3~7번 순서로 자체 제작한다. 랜드마크는 공개 6종에 직접 맞는 사례가 없어 각각 역 출입구·선로, 공장동·설비, 아파트 동·단지 배치, 대학 본관 정면, 휴게소 진입·주차 동선을 실사진과 부지 치수에 맞춘다. 대학·R&D는 패널+후퇴 창으로 만든다. 큰 신도시형 상가와 저층 주택은 165574·153146의 유형별 차이를 참고하고 현지 필지·지붕·매스로 설계한다.
- **4단계 구역 순서**: 신탄진 → 대덕산업단지(목상·문평) → 대덕테크노밸리(관평·송강, 캠퍼스) → 전민·문지 → 평촌·철도차량정비단·회덕·읍내동·경부고속도로 축 → 계족산·골프장.
- **5단계 디테일링**: 자체 가로·세로 광고판, 학원·의료·생활상권 입체 간판(162912·162304·162309·167229 참고), 골목 전용 한글 데칼, 가로수, 하천 둔치, 방음벽, 전봇대·전선을 배치한다. 공개 팩에서 직접 맞는 사례가 없는 골목 데칼은 로드뷰의 작은 벽면 표기와 퇴색을, 전봇대·전선은 기둥 위치·인입선 방향·처짐을 따른다.

---

## 3. 작업 규칙 및 환경 절차

### 3.1 Git
- 커밋은 `main`에 직접 하고 `origin main`으로 푸시한다. 기능 브랜치를 만들지 않는다. 커밋 메시지는 한국어로 쓴다.
- 커밋 제외: `cs2-import/`(생성물), `projects/*/work/_sign_cache/`, `projects/*/work/roadview_extra/`(저작권 사진), `.chrome-vr`, 워커 임시 기록(`work/kitext_*` 등).
- `cs2-kit`은 git subtree(squash)다. 원본 갱신: `git subtree pull --prefix cs2-kit https://github.com/nazunamoe/cs2-kit.git claude --squash`.

### 3.2 키트와 확장
- 원본 키트(`cs2kit.py`, `tools/`)는 고치지 않는다(업스트림 충돌 방지). 기능 추가는 `cs2-kit/local/kitext.py`(opt-in)에 둔다 — 베벨 `bevel_box`/`ax_bevel`, 개구부 옆면 `paint_reveal`, 칸 전체 UV `uv_cell`, 질감 `solid_weather`/`stone_trim`. 오염 띠 함수(`grime_band` 등)는 쓰지 않는다.
- 단색 칸·`K.paint()`는 텍스처 칸 가운데 절반만 늘여 쓴다. 글자·그림 칸은 `uv_full`/`uv_cell`을 쓴다.
- 한국형 주거는 `reports/korean_housing_lessons.md` 25항(겹침 면 0, 계단 틈 0, 모서리 끊김 0, 쨍한 색 금지, 한글 간판 글꼴 등)을 지킨다.

### 3.3 낮 발광 기준 (2026-12-02 확정 · 신규·기존 공통)
CS2는 Emissive를 야간 전용으로 분리하지 않아 낮에도 하얗게 탄다(`reports/daytime_emissive_audit.md`).
- **외부 간판·등기구**: 가로/세로 간판, 투광기, 벽등, 현관등, 캐노피 등, LED 배너, 도어록은 모두 `emissive=None` (Emissive 값 0).
- **기능성 신호**: 톨게이트 차로 신호등(`sig_green_down`, `sig_red_x`)처럼 낮에도 켜져 있어야 하는 신호만 발광을 유지한다.
- **공장 창**: 차가운 주광색 대신 난백색 `(255, 224, 176)` × 0.55로 통일한다.
- **단독주택**: `no_ext_glow=True`를 기본으로 두고 실내 창 발광만 유지한다.

### 3.4 빌드·검증·배포·게임 가져오기
- **완료 조건**: `agent.py cycle --mode final` PASS(geometry·LOD·FBX) + 근접(눈높이) 렌더 확인 + `agent.py review`.
- **교차 검토**: 워커 결과는 총괄이 diff 크기·줄끝·범위 밖 변경을 확인하고 `final`을 직접 다시 돌린 뒤 커밋한다.
- **재빌드 필수**: 생성기를 고쳤으면 반드시 다시 빌드한다(생성기만 커밋돼 결과물이 옛 버전으로 남은 사례: 한국형 P1, 엑슬루 107·108).
- **동기화**: 빌드 후 `python tools/sync_cs2_import.py <이름 일부>`로 `cs2-import/<에셋>/` 갱신 및 알베도 검사, 뷰어는 `asset-viewer\sync_preview.bat <프로젝트>`.
- **게임 가져오기**: Asset Importer에서는 `cs2-import/<에셋>` 폴더 **하나만** 고른다(프로젝트 폴더 선택 시 가짜 프리팹·같은 ID 중복 저장 오류 발생). 같은 게임 세션에서 같은 에셋을 두 번 가져오지 않으며, 메시 수정 후에는 게임을 끄고 `%USERPROFILE%\AppData\LocalLow\Colossal Order\Cities Skylines II\ImportedData\<캐시ID>\`의 해당 항목을 지운 뒤 가져온다.
- **프리셋**: 6×6 이하 주거·상업은 `Spawnable (Growable)`(이름 `_L<레벨>_<너비>x<깊이>`), 6×6 초과(석봉 7×9, RailDepot 4×8)는 `Signature`. 구역 건물은 lot마다 레벨 1~5 세트가 있어야 레벨업 시 바닐라로 바뀌지 않는다.

### 3.5 오케스트레이션 (Orca)
- 총괄이 Orca CLI(`orchestration worker-start`)로 워커를 띄우고 `worker_done`을 받아 교차 검토한다. 구현한 워커가 자기 결과를 검토하지 않는다.
- 참고 이력(2026-11-19): Antigravity `gemini-4-neon` high(단독·빌라), Codex `gpt-6.2-astra` low(kitext 적용 4워커).

### 3.6 다른 PC에서 작업 시작 절차
1. **최신 코드 받기**: 저장소 루트에서 `git pull origin main`.
2. **문서 읽기 순서**:
   1. `HandOff.md`
   2. `reports/korean_housing_lessons.md`
   3. 대상에 따라 `reports/saeyeoul_streetview_improvement_plan.md`, `reports/daytime_emissive_audit.md`, `docs/asset_roadmap.md`
   4. 해당 프로젝트 폴더의 `STYLE_BRIEF.md`·`shape_notes.md`
3. **로컬 생성물 동기화 (`output/`·`cs2-import/`·뷰어는 커밋 제외)**:
   - `cs2-kit/tools/blender_path.txt`를 해당 PC의 `blender.exe` 경로로 맞춘다.
   - 필요한 에셋을 `cs2-kit/`에서 `python tools/agent.py cycle --project <프로젝트> --mode final`로 빌드한다(한글 간판 에셋은 `HMKMRHD`·`H2GTRE`·`H2HDRM`·`HMKMMAG` 글꼴 필요).
   - 저장소 루트에서 `python tools/sync_cs2_import.py` (또는 `<이름 일부>`)로 `cs2-import/<에셋>/` 생성 및 알베도 검사를 마친다.
   - 뷰어 확인은 `asset-viewer\sync_preview.bat` 실행 후 `asset-viewer\run.bat`.
   - 한국형 저밀도 구역 아이콘은 `cs2-kit/projects/korean-detached/icons/KR_LowResidential.svg`를 `cs2-import/ZoneIcons/`에 복사한다.
4. **인게임 재가져오기**: 게임 종료 상태에서 `ImportedData` 기존 캐시를 지운 뒤 `cs2-import/<에셋>` 폴더 하나만 선택해 가져온다.
5. **새여울 로드뷰 사진이 필요할 때**: 부록의 "새여울 로드뷰 수집 원본 및 다른 PC 재수집 방법"을 따른다.

---

## 4. 참고 자료

### 4.1 구독 후보 에셋 (호환 미확인)

| 이름 | 용도 | 제작자 |
|---|---|---|
| KR Apartment Set | 판상형 아파트 | 의릴라 |
| CS Korean Style Piloti Villa Set | 필로티 빌라 | uzacha |
| Cities Shopping Town - Korean Commercial Building 2 | 근생 상가 | deokpal |
| CS Korean E-Mart | 대형마트 | uzacha |
| CS KR Parking Pack | 주차 데칼 | 미확인 |
| Apartment Plan (모드) | 아파트 단지 구획 | zacumyou |

### 4.2 참고 보고서 및 외부 링크

- `cs2-kit/projects/EXLLU_인수인계.md` — 엑슬루타워 세부 인수인계.
- `docs/asset_roadmap.md` — 단기·중기·장기 에셋 로드맵(P1~P3).
- `docs/korean_asset_pack_plan.md` — 한국형 에셋팩 후속 제작 순서.
- `reports/saeyeoul_streetview_improvement_plan.md` — 새여울 커뮤니티센터 일대 23개 지점 로드뷰 46장 분석 및 후속 개선안.
- `reports/daytime_emissive_audit.md` — 전 에셋 38종(114 Emissive PNG) 낮 발광 정량 점검 및 결정 항목 7건.
- `reports/korean_housing_lessons.md` — 한국형 주거 재발 방지 규칙 25항.
- `reports/detail_gap_analysis.md` — uzacha 대비 디테일 차이 원인(재질 반응·폴리곤 배분·부지·알베도)과 P0~P2 권고.
- `reports/korean_lowrise_zone_guide.md` — 한국 주거 구역 등록 방식.
- `maps/sintanjin_jeonmin/ROAD_LANE_GUIDE.md`, `SATELLITE_UPGRADE.md` — 차선 가이드·위성 오버레이.
- 외부 링크: [나무위키 CS2 애셋 목록](https://namu.wiki/w/시티즈:%20스카이라인%20II/모드/애셋) · [Apartment Plan](https://github.com/zacumyou/ApartmentPlan) · [디시 한국형 아파트 에셋 정리](https://m.dcinside.com/board/citiesskyline/105876) · [CS2 Wiki 에셋 임포트](https://cs2.paradoxwikis.com/Assets:_Importing)

---

## 부록. 에셋별 세부 작업 이력

### 엑슬루타워 12개 동
- 2026-11-19: 창호 3D 창틀·야간 발광 조정, 유리 광택 `0.38→0.875`, P1 저층부 예산 재배분·P2 창 실내 깊이, 출입구 석재 받침 베벨. 미빌드로 남았던 107·108동(92,660 tris)을 재빌드(71,438 tris, 105·106과 동일).
- 2026-12-02: 낮 발광 일괄 수정(105~108동 `crown_sign`·`wayfind_sign` `emissive=None`, 12동 소형 항공장애등 등은 권장대로 유지).
- 삼각형: 101·104·109·112 55k / 102·103·110·111 76.7k / 105~108 71.5k.

### 파란 지붕 공장 4종
- Small 3×4 · Mid 4×6 · Large 6×6 · RailDepot 4×8(시그니처). 가상 상호 간판(들빛산기·세별정밀·맑은터테크·새솔철도검수).
- 2026-11-19: 3D 창틀·작업장 점등, 채도 하향·광택 변주, P1 폴리곤 증액(골강판·물받이·하역장 캐노피), 창대·인방·하역 에이프런 베벨. main 10.6k / 13.2k / 17.2k / 16.6k.
- 2026-12-02: 낮 발광 일괄 수정(`sign_plate`·`light_warm`·`signal_red` `emissive=None`, `window` 차가운 주광색 → 난백색 `(255, 224, 176)` × 0.55).
- 근접 실사진이 없어 사진 정량 비교는 미실시.

### 신탄진IC 톨게이트
- `SintanjinTollgate_L1_6x4`, 7차선 비대칭 아치·3갠트리. X/V 차로 신호는 서측 아치 전면 테두리 상단에 밀착(가림 해소).
- 2026-11-19: `trim_white` 6 m 타일로 삼각형 절감 후 캐노피 하부 강재·부스 디테일 재투자, 드레인 부재 겹침면 수정, 기둥 받침·부스 지붕 캡 베벨. main 20.3k.
- 2026-12-02: 낮 발광 일괄 수정(캐노피 `lamp_strip`·`led_banners` `emissive=None`, 차로 신호등 `sig_green_down`·`sig_red_x`와 부스 창만 유지).

### 석봉동 행정복지센터
- `SeokbongWelfareCenter_L1_7x9`(시그니처).
- 2026-11-18: 경사로–동측 데크 연결(2안), 로컬푸드 통창·간판, 현관 LED, 서측 2층 테라스 완료(근거 `work/ramp_link_report.md`, 비교 `work/*_compare.png`).
- 2026-11-19: 백색 패널 명도 하향·줄눈 노멀, 태양광 거치대 하부 비가시 부재 제거(`48.7k→39.9k`) 후 옥상 설비·코핑·물끊기 재투자, 창대·인방 베벨(`→44.3k`). 위성 외곽 일치 64% 유지.
- 2026-12-02: 낮 발광 일괄 수정(`lamp_strip`·`sign_monolith`·`sign_localfood`·`sign_center_roof`·`sign_welfare_led` 모두 `emissive=None`, 실내 창만 유지).

### 고속도로 소품 7종
- 방음벽(투명·흡음), 문형·측주식 녹색 표지, W빔 가드레일(1단·2단), 콘크리트 중앙분리대. 실사진 23매 근거, 치수·출처는 `shape_notes.md`.

### 신탄진형 단독주택 (01~04 · 변형 01B·01C·02B·03B)
- **1단계 · 01호 (2026-11-19)**: 신탄진 일대 단독주택 24동 거리뷰 120장 조사 → [단독주택 설계 기준](cs2-kit/projects/korean-detached/STYLE_BRIEF.md) 작성. 고동색 벽돌·옥상 테라스 01호(2×3칸) 승인(겹침 면 0).
- **02호 (2026-11-22)**: `SintanjinHouse02_L1_2x2`(2층 벽돌 마당형·모임지붕·좁은 발코니·현관 차양·담장/대문) 제작. main 8,912 / LOD1 3,532 / LOD2 154(+창 90), 겹침 면·알베도 경고 0, 01호 변경 전후 바이트 동일 검증.
- **11-24 피드백 수정 및 03·04호 신규 (2026-11-28)**: 01·02 화분 제거, 공용 문 개선(방화문 통짝·입체 패널·도어락·레버·경첩·트랜섬 1장, 유리문 가로대·긴 손잡이, 화강석 문선·문턱), 창 화강석 창대·벽돌 세워쌓기 인방, 벽돌 3변형·모서리 노멀·줄눈 홈·광택 변주, 02 대문 프레스 강판(01 13,948 / 02 10,906 tris). 03호 `SintanjinHouse03_L1_2x2`(흑회 벽돌 + 전면 외부계단 18단·막힌 난간벽·갓돌·레일·계단 밑 창고문·담장, 10,146 tris) 및 04호 `SintanjinHouse04_L1_2x2`(1층 근린상가 2곳·가상 간판·어닝·세로 간판 + 2층 적갈 벽돌·평지붕·물탱크, 7,572 tris) 신규(근거 석봉동 파노라마 `d03_*`·`d04_*`, 눈높이 1.6 m 렌더 `previews/eye_1128/`). 전/후 비교 `previews/compare_1124_fix/`(커밋 제외).
- **11-28 2차 피드백 수정 및 04호 낮 과발광 제거 (2026-11-29)**: 지붕 흰 점선 원인(처마 끝 0.13 m 막새 상자 반사·기와 타일 UV 여백 부족)을 처마 연속 막새 띠·두꺼운 용마루/추녀·기와 칸 여백 16 px·광택 0.12~0.26·ControlMask 변주 해제·LOD2 단색 기와로 해소. 01 정면 90° 회전(`front_rot`, 13.9×14.5 m), 03 계단·담장 회백 스타코, 04 옥상 우레탄 방수·옥탑 계단실·실외기·드레인·통기관 보강 및 간판·벽등·도어록 셀 `emissive=None` 처리(Emissive 해당 칸 최대 0, `previews/house04_sign_fix.png`). 01 12,640 / 02 9,358 / 03 8,670 / 04 8,494 tris. 비교 `previews/compare_1129_fix/`(커밋 제외). 구역 아이콘 `icons/KR_LowResidential.svg` 제작.
- **변형 4종 신규 및 01~03 낮 발광 통일 (2026-12-02, `SIMSREALITY`)**: `detached_core.py` `granite` 아틀라스 키 폴백(`_pick_reg`) 보완 후 9종 로컬 재빌드·동기화. 변형 4종 `SintanjinHouse01B_L1_2x3`(적갈 벽돌·암회청 모임지붕·암회 샷시), `SintanjinHouse01C_L1_2x3`(흑회 벽돌·평지붕 옥상·흰 PVC), `SintanjinHouse02B_L1_2x2`(회백 스타코·암회청 모임지붕·미장 담장), `SintanjinHouse03B_L1_2x2`(적갈 벽돌·외부계단·평지붕·벽돌 담장) 신규 제작(`no_ext_glow=True`, main 8,662~13,264 tris, COPLANAR·알베도 경고 0, 눈높이 1.6 m·지붕 근접 검토 PASS). 이어 01~03호에도 `no_ext_glow=True` 통일 적용.

### 신탄진형 다세대 빌라 (A01~D01)
- **1단계 (2026-11-19)**: 빌라 24동 거리뷰 120장 조사 → [빌라 설계 기준](cs2-kit/projects/korean-villa/STYLE_BRIEF.md)에 중밀도 후보 4종 정리. 기존 사진 원본이 없어 덕암동 거리뷰를 새로 확보해 대표형으로 합성(옥상 내부 등은 추정/위성 미확인).
- **A01 · B01 (2026-11-22)**: `SintanjinVillaA01_L1_2x3`(적갈 벽돌·흰 띠/모서리·4층 필로티, main 14,782 tris), `SintanjinVillaB01_L1_2x3`(차콜 벽돌·좌측 수직 계단실·흑화강석 띠·1+2면 필로티, main 18,794 tris, A01 21파일 바이트 동일 검증).
- **11-24 피드백 수정 및 C01·D01 신규 (2026-11-28)**: B01 공동현관을 정면 코어에서 주차 후면 벽(`y=8.0`, 카스토퍼 뒤) 보행 통로 끝으로 이동·정면 캐노피 제거. `villa_core.py` 공용 문 헬퍼(`add_glass_entry_door`·`add_steel_door`·`add_rooftop_door`·`wall_with_doors`)로 A01·B01 문 3종 교체(A01 17,248 / B01 21,116 tris). `SintanjinVillaC01_L1_2x3`(흰 미장·정면 수직 돌출창 2열·5층 필로티, 26,562 tris) 및 `SintanjinVillaD01_L1_3x3`(1층 상가 2칸·가상 간판 신탄칼국수/덕암컴퓨터·고동 벽돌·중앙 박공, 17,186 tris) 신규(브리프 수치 기반 대표형, 상세 `shape_notes.md`).
- **낮 발광 일괄 수정 (2026-12-02, `SIMSREALITY`)**: A01~D01 `lamp` 및 D01 `shop_signs` `emissive=None`.

### 한국형 근린상가 01
- `SintanjinCornerShop01_L1_2x2`: 3층+옥탑·박공 파라펫, 석재 외벽·후퇴 창호·노란 간판·파란 차양·가상 상호. 사진 실측 복제가 아닌 대표형(치수 추정).
- **제작 (2026-11-22)**: 11-09 옛 모델 복구 실패 후 세션 스크립트·사용자 사진으로 현행 키트에 재구성. 세로 간판 비율·발광 반려 수정 후 main 9,580 / LOD1 3,440 / LOD2 154(+창 102) PASS.
- **11-24 피드백 수정 (2026-11-28)**: 간판·조명·창 발광 하향(노브 `EMIS_*`), 석재 줄눈·판 편차 강화, 1층 셔터 박스·가이드 레일·걸레받이·간판 테·차양 팔·창대·인방·코핑·실외기·냉매관 및 문 3종(유리문·후면 계단실·옥탑 철문) 보강. main 12,860 / LOD1 3,910 / LOD2 154(+창 102) PASS.
- **낮 발광 일괄 수정 (2026-12-02, `SIMSREALITY`)**: `signs`·`vsign`·`lamp` 모두 `emissive=None`.

### 새여울 로드뷰 수집 원본 및 다른 PC 재수집 방법
- 조사 범위: 신탄진동 새여울 커뮤니티센터 일대(위도 `36.447130~36.452071`, 경도 `127.431133~127.435242`, 약 450×550 m), 23개 지점, 2026-10-06 촬영 46장(단독 20장/10지점, 상가 12장/6지점, 빌라 14장/7지점).
- 원본 46장은 저작권 보호와 `.gitignore` 규칙에 따라 커밋 제외 경로인 `cs2-kit/projects/korean-detached/work/roadview_extra/saeyeoul_20261202/`(`SIMSREALITY`)에만 저장되어 있어 다른 PC에는 없다.
- 다른 PC에서 사진이 필요하면 `reports/saeyeoul_streetview_improvement_plan.md` 1.1절 표의 23개 지점 좌표로 네이버 지도(`map.naver.com`) 거리뷰 파노라마 ID(`p=<id>`)를 확인하거나 브라우저 컨텍스트 API(`/p/api/panorama/nearby/{lon}/{lat}/3`)로 ID를 조회한 뒤, `cs2-kit/`에서 아래 명령으로 내려받는다(커밋·에셋 복사 금지).
  ```bash
  python tools/naver_pano_view.py projects/korean-detached/work/roadview_extra/saeyeoul_20261202 <PANO_ID> <이름>:<yaw>:<pitch>:<fov>
  ```
