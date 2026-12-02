# HandOff — 신탄진·대덕 권역 CS2 재현

이 저장소에서 일하는 **모든 AI 에이전트(Claude · Codex · Antigravity)와 사람**이 작업 전에 읽는 인수인계서입니다.

- 내용을 바꾸면 [`HandOff_HISTORY.md`](HandOff_HISTORY.md) 맨 아래에 한 줄(날짜 · 작성자 · 구분 · 섹션 · 요약)을 추가합니다. 기존 이력 줄은 고치지 않습니다.
- 작성자는 구분 가능하게 적습니다. 예: `Claude Opus 5.5 (Claude Code)`, `Codex gpt-6.2-astra`, `Antigravity Gemini 4 Neon`, `Hyeonsu99`.
- 확인하지 않은 내용은 `미확인`으로 표시합니다. 게임 안에서 확인하지 않은 결과는 `인게임 미확인`입니다.
- 엑슬루타워 세부 인수인계는 `cs2-kit/projects/EXLLU_인수인계.md`, 한국형 주거 재발 방지 규칙은 `reports/korean_housing_lessons.md`에 있습니다.

---

## 1. 한눈에 보기 (2026-12-02 기준)

**목표**: 대전 신탄진~대덕테크노밸리~전민·문지 권역(약 9×10 km)을 Cities: Skylines II에서 위성 사진 수준으로 재현한다(맵 14.336 km, 1:1).
**원칙**: 에셋을 더 만들기 전에 엑슬루 주변 1 km²를 게임 안에서 끝까지 완성해 스케일·성능·부족한 에셋을 확인한다.

| 구분 | 항목 | 상태 | 위치 |
|---|---|---|---|
| 맵 | 범위 확정·높이맵 재생성 | 대기 (사용자 결정) | `maps/sintanjin/`, `maps/tools/` |
| 맵 | 위성 오버레이·차선 가이드·맵 구축 모드 | 완료 (인게임 미확인) | `maps/sintanjin_jeonmin/` |
| 에셋 | 엑슬루타워 12개 동 | 완료 (105~108 낮 발광 수정 `57d2cee`, 인게임 미확인) | `cs2-kit/projects/exllu-101`~`112` |
| 에셋 | 파란 지붕 공장 4종 | 완료 (낮 발광 수정 `57d2cee`, 인게임 미확인) | `cs2-kit/projects/blue-factory/` |
| 에셋 | 신탄진IC 톨게이트 | 완료 (낮 발광 수정 `57d2cee`, 인게임 미확인) | `cs2-kit/projects/sintanjin-tollgate/` |
| 에셋 | 석봉동 행정복지센터 | 완료 (낮 발광 수정 `57d2cee`, 남은 확인 있음, 인게임 미확인) | `cs2-kit/projects/seokbong-welfare-center/` |
| 에셋 | 고속도로 소품 7종 | 완료 (인게임 미확인) | `cs2-kit/projects/highway-props/` |
| 에셋 | 신탄진형 단독주택 (저밀도) | 01~04 + 변형 4종(01B·01C 2×3, 02B·03B 2×2) 총 8종 final/review PASS, 낮 발광 수정(`5481768`·`57d2cee`), 인게임 미확인 | `cs2-kit/projects/korean-detached/` |
| 에셋 | 신탄진형 다세대 빌라 (중밀도) | A01·B01·C01·D01 final/review PASS, 낮 발광 수정(`57d2cee`), 전 4종 인게임 미확인 | `cs2-kit/projects/korean-villa/` |
| 에셋 | 한국형 근린상가 01 (저밀도 상업 후보) | final/review PASS, 낮 발광 수정(`57d2cee`), 인게임 미확인 | `cs2-kit/projects/korean-neighborhood-shop/` |
| 에셋 | 새여울 후속 에셋 (상가 02~04 · 빌라 E~H · 단독 05~07 + 기존 경량 보강) | **방향 확정 · 미착수** (사용자 착수 지시 대기) | `reports/saeyeoul_streetview_improvement_plan.md` |
| 에셋 | 1970~90년대풍 한국형 주택 4종 | **폐기** (2026-11-19) | git 기록 `748f6a5` |
| 도구 | 로컬 키트 확장 `kitext`, 알베도 검사 | 완료 | `cs2-kit/local/kitext.py`, `tools/albedo_check.py` |
| 도구 | 에셋 뷰어 | 사용 중 | `asset-viewer/` (`run.bat`) |

---

## 2. 에셋별 상태

### 엑슬루타워 12개 동 — 완료
- 2026-11-19: 창호 3D 창틀·야간 발광 조정, 유리 광택 0.38→0.875, P1 저층부 예산 재배분·P2 창 실내 깊이, 출입구 석재 받침 베벨.
- 107·108동은 생성기만 바뀌고 결과물이 옛 버전(92,660 tris)으로 남아 있던 것을 재빌드(71,438, 105·106과 동일). **게임에 이미 넣었다면 다시 가져와야 한다.**
- 2026-12-02: 낮 발광 일괄 수정(105~108동 최상층 대형 간판 `crown_sign`·지상 안내판 `wayfind_sign` `emissive=None`, 12동 소형 항공장애등 등은 권장대로 유지). final/review PASS, `cs2-import`·뷰어 동기화 완료, 인게임 미확인.
- 삼각형: 101·104·109·112 55k / 102·103·110·111 76.7k / 105~108 71.5k.

### 파란 지붕 공장 4종 — 완료
- Small 3x4 · Mid 4x6 · Large 6x6 · RailDepot 4x8(시그니처). 가상 상호 간판(들빛산기·세별정밀·맑은터테크·새솔철도검수).
- 2026-11-19: 3D 창틀·작업장 점등, 채도 하향·광택 변주, P1 폴리곤 증액(골강판·물받이·하역장 캐노피), 창대·인방·하역 에이프런 베벨. main 10.6k/13.2k/17.2k/16.6k.
- 2026-12-02: 낮 발광 일괄 수정(`sign_plate`·`light_warm`·`signal_red` `emissive=None`, `window` 차가운 주광색→난백색 `(255,224,176)` × 0.55). final/review PASS, `cs2-import`·뷰어 동기화 완료, 인게임 미확인.
- 사진 정량 비교는 근접 실사진이 없어 미실시.

### 신탄진IC 톨게이트 — 완료
- `SintanjinTollgate_L1_6x4`, 7차선 비대칭 아치·3갠트리. X/V 차로 신호는 서측 아치 전면 테두리 상단에 밀착(가림 해소).
- 2026-11-19: `trim_white` 6 m 타일로 삼각형 절감 후 캐노피 하부 강재·부스 디테일 재투자, 드레인 부재 겹침면 수정, 기둥 받침·부스 지붕 캡 베벨. main 20.3k.
- 2026-12-02: 낮 발광 일괄 수정(캐노피 `lamp_strip`·`led_banners` `emissive=None`, 차로 신호등 `sig_green_down`·`sig_red_x`와 부스 창만 유지). final/review PASS, `cs2-import`·뷰어 동기화 완료, 인게임 미확인.

### 석봉동 행정복지센터 — 완료, 남은 확인 있음
- `SeokbongWelfareCenter_L1_7x9`(시그니처). 경사로–동측 데크 연결(2안), 로컬푸드 통창·간판, 현관 LED, 서측 2층 테라스 등은 2026-11-18 완료(근거 `work/ramp_link_report.md`, 비교 이미지 `work/*_compare.png`).
- 2026-11-19: 백색 패널 명도 하향·줄눈 노멀, 태양광 거치대 하부 비가시 부재 제거(48.7k→39.9k) 후 옥상 설비·코핑·물끊기 재투자, 창대·인방 베벨(→44.3k). 위성 외곽 일치 64% 유지.
- 2026-12-02: 낮 발광 일괄 수정(`lamp_strip`·`sign_monolith`·`sign_localfood`·`sign_center_roof`·`sign_welfare_led` 모두 `emissive=None`, 실내 창만 유지). final/review PASS, `cs2-import`·뷰어 동기화 완료, 인게임 미확인.
- **남은 확인**: 북측동 3층 띠 색(`brown_panel` vs 준공 사진의 짙은 회색) 사용자 판단, 남동 표지석 구성, 계단·국기게양대·전실 치수(추정값).

### 고속도로 소품 7종 — 완료 (인게임 미확인)
- 방음벽(투명·흡음), 문형·측주식 녹색 표지, W빔 가드레일(1단·2단), 콘크리트 중앙분리대. 실사진 23매 근거, 치수·출처는 `shape_notes.md`.

### 신탄진형 단독주택

- 1단계 완료. 신탄진 일대 단독주택 24동의 거리뷰 120장을 조사하고 [단독주택 설계 기준](cs2-kit/projects/korean-detached/STYLE_BRIEF.md)에 유형별 치수와 색을 정리했다.
- 2단계는 고동색 벽돌과 옥상 테라스를 갖춘 01호(2×3칸)까지 승인했다. 최종 검사에서 겹침 면은 0개였다.
- 2026-11-22 후속 승인으로 02호 `SintanjinHouse02_L1_2x2`(2층 벽돌 마당형·모임지붕·좁은 발코니·현관 차양·담장/대문) 제작. 총괄 final 재실행·근접/야간 교차 review PASS, main 8,912/LOD1 3,532/LOD2 154(+창90), 겹침 면·알베도 경고 0. 01 변경 전후 OBJ·텍스처 바이트 동일 근거 확인. Desktop output·cs2-import·뷰어 동기화 완료.
- 2026-11-28 11-24 인게임 피드백 수정(Orca 워커): 01·02 화분 메시 완전 제거, 공용 문 개선(현관 방화문 통짝·입체 패널·디지털 도어락·레버·경첩·트랜섬 1장, 유리문 가로대·긴 손잡이, 모든 문 화강석 문선·문턱), 창 화강석 창대·벽돌 세워쌓기 인방, 벽돌 3변형·모서리 노멀·줄눈 홈·광택 변주, 02 대문 프레스 강판. 01 13,948/4,056/152(+창78), 02 10,906/3,544/154(+창88). 전/후 비교 `previews/compare_1124_fix/`(Desktop, 커밋 안 함).
- 2026-11-28 03호 `SintanjinHouse03_L1_2x2`(흑회 벽돌 + 전면 흰 미장 외부계단 18단·막힌 난간벽·갓돌·레일·계단 밑 창고문, 흰 담장) 10,146/2,788/144(+창76), 04호 `SintanjinHouse04_L1_2x2`(1층 근린상가 2곳·가상 상호 간판·천막 어닝·세로 간판 + 2층 적갈 벽돌·평지붕 파라펫·물탱크) 7,572/2,582/70(+창82) 신규. 근거 사진은 석봉동 파노라마 d03_*·d04_*(SOURCES.md). 4종 final·review PASS, 겹침 면·알베도 경고 0, 눈높이 1.6 m 원근 낮/밤 렌더(`eye_render.py`, `previews/eye_1128/`). 인게임 미확인.
- 2026-11-29 11-28 인게임 2차 피드백 수정(Orca 워커): 지붕 흰 점선의 원인은 처마 끝 0.13 m 막새 상자 수백 개의 해 반사와 기와 타일 UV 여백 부족(밉맵 격자선)이었다. 처마 연속 막새 띠·두꺼운 용마루/추녀(둥근 수키와 관)·기와 칸 여백 16 px·광택 0.12~0.26·ControlMask 변주 해제·LOD2 단색 기와로 해소. 01은 현관·테라스가 도로를 보도록 90° 회전(`front_rot`, 2×3 부지 안 13.9×14.5 m). 03 계단·담장은 회백 스타코, 04는 간판 발광 0.20(바탕 0.06)·창 ×0.55·등 0.30과 옥상 우레탄 방수·옥탑 계단실·실외기·드레인·통기관. 01 12,640/4,096/152, 02 9,358/3,584/154, 03 8,670/2,828/144, 04 8,494/2,738/82, final·review PASS, 겹침 면·알베도 경고 0. 비교 `previews/compare_1129_fix/`(Desktop, 커밋 안 함). 한국형 저밀도 주거 구역 아이콘 `icons/KR_LowResidential.svg`(배포 `cs2-import/ZoneIcons/`). 인게임 미확인.
- 2026-11-29 04호 간판 낮 과발광 완전 제거(Orca 워커): 0.20으로 낮춰도 CS2가 Emissive를 야간 전용으로 분리하지 않아 낮에 하얗게 탐 → 04(`shop_1f`)만 간판 시트·벽등/현관등·도어록 셀 `emissive=None`(Emissive.png 해당 칸 최대 0, 창 실내등만 남김). 01~03 영향 없음. 8,494/2,738/82, final·review PASS, 낮 눈높이 렌더 `previews/house04_sign_fix.png`. 인게임 미확인.
- 2026-12-02 로컬 9종 재빌드·동기화 및 단독주택 변형 4종 신규 제작(Orca 순차 워커, 커밋 미실시): `detached_core.py`의 `granite` 아틀라스 키 폴백(`_pick_reg`)을 보완해 근린상가 01·빌라 A01~D01·단독 01~04 총 9종과 `KR_LowResidential.svg`를 이 PC에서 재빌드·동기화했다. 이어서 변형 4종 `SintanjinHouse01B_L1_2x3`(적갈 벽돌·암회청 모임지붕·암회 샷시), `SintanjinHouse01C_L1_2x3`(흑회 벽돌·평지붕 옥상·흰 PVC), `SintanjinHouse02B_L1_2x2`(회백 스타코·암회청 모임지붕·미장 담장), `SintanjinHouse03B_L1_2x2`(적갈 벽돌·외부계단·평지붕·벽돌 담장)을 제작했다(`no_ext_glow=True`, main 8,662~13,264 tris, COPLANAR 0, 알베도 경고 0, 눈높이 1.6 m·지붕 근접 렌더 총괄 교차 검토 PASS, `cs2-import`·뷰어 동기화). 전 에셋 38종 낮 발광 일괄 점검 보고서 `reports/daytime_emissive_audit.md` 작성(안전 12, 주의 11, 조치 권장 15). 전부 인게임 미확인.

- 2026-12-02 낮 발광 일괄 수정(Orca 순차 워커): 단독 01~03호에 `no_ext_glow=True` 통일 적용(벽등·도어록 외부 발광 0), 빌라 A01~D01의 `lamp`·D01 `shop_signs` 및 근린상가 01의 `signs`·`vsign`·`lamp` 모두 `emissive=None` 처리. 10개 프로젝트 18종 재빌드·final/review PASS·`cs2-import`/뷰어 동기화 완료, 인게임 미확인.

### 신탄진형 다세대 빌라

- 1단계 완료. 빌라 24동의 거리뷰 120장을 조사하고 [빌라 설계 기준](cs2-kit/projects/korean-villa/STYLE_BRIEF.md)에 중밀도 주거 후보 4종을 정리했다.
- 후보는 적갈색 벽돌과 흰 모서리의 4층 필로티형, 차콜색 벽돌과 석재의 4층 필로티형, 흰 미장과 돌출창의 4~5층 필로티형, 1층 상가 겸용형이다.
- 2026-11-22: A형 `SintanjinVillaA01_L1_2x3` 제작. 적갈 벽돌·흰 띠/모서리·4층 필로티, main 14,782 / LOD1 5,462 / LOD2 222(+창 156). Claude 구현 후 Codex 총괄 final 재실행·근접 교차 review PASS, COPLANAR·알베도 경고 0. `cs2-import`·뷰어 동기화 완료, 인게임 미확인.
- 2026-11-22 후속 승인으로 B형 `SintanjinVillaB01_L1_2x3` 제작. 차콜 벽돌·좌측 수직 계단실·흑화강석 띠·1+2면 필로티, main18,794/LOD1 4,478/LOD2 216(+창144). 별도 Codex 구현 후 총괄 final 재실행·근접/야간 review PASS, 겹침면·알베도 경고0. A01 OBJ·PNG21파일 바이트 동일, Desktop output·cs2-import·뷰어 갱신.
- 기존 사진 원본은 이 PC에 없어 덕암동 거리뷰를 새로 확보했다. 대표형 합성이며 옥상 내부 등은 추정/위성 미확인이다. 후속 순서는 `docs/korean_asset_pack_plan.md` 참고.
- 2026-11-28 (11/24 인게임 피드백): B01 공동현관을 8 m 정면 코어에서 주차 후면 벽(y=8.0, 카스토퍼 뒤) 보행 통로 끝으로 옮기고 정면 캐노피를 없앴다(외관·재질 유지). `villa_core.py`에 공용 문 헬퍼(`add_glass_entry_door`·`add_steel_door`·`add_rooftop_door`·`wall_with_doors`)를 추가해 A01·B01의 공동현관·보조문·옥탑문을 다크 알루미늄 문틀·울거미·바 손잡이·도어체크·경첩·샴페인 문선/인방으로 교체. A01 main 17,248 / LOD1 5,664 / LOD2 218(+창150), B01 21,116 / 4,688 / 218(+창148).
- 2026-11-28: C형 `SintanjinVillaC01_L1_2x3`(흰 미장·정면 수직 돌출창 2열·5층 필로티, 26,562 / 6,238 / 208+창200)과 D형 `SintanjinVillaD01_L1_3x3`(1층 근린상가 2칸·가상 간판 신탄칼국수/덕암컴퓨터·고동 벽돌·중앙 박공, 17,186 / 4,974 / 142+창200) 제작. 새 로드뷰 없이 브리프 수치 기반 대표형. 공동현관은 B01 기준대로 정면 돌출 없이 후면 벽(C)·매립형(D). 4종 final·review PASS, 겹침 면·알베도 경고 0, cs2-import·뷰어 동기화. 인게임 미확인(유리 깜빡임·야간·LOD 포함). 상세는 `shape_notes.md`.

### 폐기: 1970~90년대풍 한국형 주택 4종 (`korean-lowrise`)
- "너무 올드하고 모델링이 어색하다"는 판단으로 2026-11-19 삭제. 코드: `git show 748f6a5:cs2-kit/projects/korean-lowrise/house_core.py`.
- 여기서 나온 지적 25건은 `reports/korean_housing_lessons.md`로 정리해 새 단독·빌라에 적용한다.

### 한국형 근린상가 01
- `SintanjinCornerShop01_L1_2x2`: 3층+옥탑·박공 파라펫, 석재 외벽·후퇴 창호·노란 간판·파란 차양·가상 상호. 11-09 옛 모델 파일은 복구 실패했으나 세션의 스크립트와 사용자 사진을 복구해 마지막 방향을 키트로 재구성했다.
- 2026-11-22: Claude 구현 후 Codex 총괄 final 재실행·근접 낮밤 교차 review PASS. 세로 간판 비율·발광은 교차 검토 지적으로 수정했다. main 9,580/LOD1 3,440/LOD2 154(+창 102), 겹침 면·알베도 경고 0, `cs2-import`·뷰어 동기화 완료.
- 2026-11-28: 11-24 인게임 피드백 수정. 간판·조명·창 발광을 크게 낮췄고(노브 `EMIS_*`, 노란 간판은 바탕만 발광) 석재 줄눈·판 편차를 강화했다. 1층 셔터 박스·가이드 레일·걸레받이·간판 테·차양 팔, 창대·인방·코핑 띠, 실외기·냉매관을 보강했다. 유리문 손잡이·가로대, 후면 계단실 철문·차양, 옥탑 철문·차양을 개선했다. main 12,860/LOD1 3,910/LOD2 154(+창102), final·review PASS, 겹침 면·알베도 경고 0. 발광 세기는 인게임 미확인.
- 사진 실측 복제가 아닌 대표형(치수 추정), 상업 Growable 등록·입주·야간 조명 동작·LOD 전환은 인게임 미확인. 레벨 1~5 세트 미제작.

### 새여울 커뮤니티센터 일대 로드뷰 분석 및 후속 제작 방향 (2026-12-02 확정 · 미착수)

- **로드뷰 분석 요약**: 신탄진동 새여울 커뮤니티센터 일대(위도 `36.447130~36.452071`, 경도 `127.431133~127.435242`, 약 450×550 m)에서 **23개 지점, 2026-10-06 촬영 로드뷰 46장**(단독 20장/10지점, 상가 12장/6지점, 빌라 14장/7지점)을 확보·분석해 `reports/saeyeoul_streetview_improvement_plan.md`에 정리했다.
- **원본 사진 위치 및 다른 PC 재수집 방법**: 원본 사진 46장은 저작권 보호와 `.gitignore` 규칙에 따라 커밋 제외 경로인 `cs2-kit/projects/korean-detached/work/roadview_extra/saeyeoul_20261202/`에만 저장되어 있어 **다른 PC에는 없다**. 다른 PC에서 사진이 필요하면 `reports/saeyeoul_streetview_improvement_plan.md` 1.1절 표의 23개 지점 좌표(위도·경도)로 네이버 지도(`map.naver.com`) 거리뷰에서 파노라마 ID(`p=<id>`)를 확인하거나 브라우저 컨텍스트의 인근 파노라마 API(`/p/api/panorama/nearby/{lon}/{lat}/3`)로 ID를 조회한 뒤, `cs2-kit/`에서 `python tools/naver_pano_view.py projects/korean-detached/work/roadview_extra/saeyeoul_20261202 <PANO_ID> <이름>:<yaw>:<pitch>:<fov>` 명령으로 내려받는다(커밋·에셋 복사 금지).
- **사용자 확정 방향 (2026-12-02)**:
  - **빌라**: 기존 A~D 변형 대신 새 디자인 4종을 전부 제작한다.
    - `SaeyeoulVillaE01`: 80~90년대 4층 비필로티 장방형 연립(`3×2` 또는 `4×2`, 노후 크림/백색 미장·전면 통샷시 베란다·계단실 옥탑).
    - `SaeyeoulVillaF01`: 90~2000년대 초 백고벽돌 비필로티 개방 포치 다세대(`2×3` 또는 `3×2`, 옥상 기둥+장식 난간·노출 가스관/계량기 다발).
    - `SaeyeoulVillaG01`: 2000년대 분홍화강석 클래식 몰딩 반필로티 빌라(`2×3` 또는 `3×3`, 흑화강석 기단·삼각 페디먼트+아치 렉산 캐노피·배불뚝이 난간·3D 가상 건물명).
    - `SaeyeoulVillaH01`: 2010년대 후반 사선 포인트 현대형 빌라(`2×3` 또는 `3×3`, 흰 미장+저채도 남청/테라코타 사선 프레임·발코니 미니태양광).
  - **단독주택**: 새여울 골목형 신규 `SaeyeoulHouse05~07`(`2×2` 주력 — 05: 1층 지붕개량+선룸형, 06: 장식블록+2층 판넬증축형, 07: 통샷시 확장+차고 일체형) 추가와 기존 `01~04`·변형(`01B·01C·02B·03B`)의 경량 보강(경사 태양광 패널 가대, 격자 방범창, 노출 가스관·보일러 연통, 스텐 대문·평슬래브 문주 등)을 병행한다.
  - **근린상가**: 생활밀착형 신규 `SaeyeoulShop02~04`(02: 2층 혼합 외장+좌측 계단실 반원 아치창, 03: 3층 세로 타일+2층 통샷시 복도+1층 3점포, 04: 3~4층 코너 먹자/PC방형)를 제작한다. 혼합 외장·밀도 높은 가상 상호 간판·시트지 래핑(`WIN_BLOCKED=0` 유지)·현수막·외부 간판/투광기 `emissive=None`을 적용한다.
- **추천 착수 순서 및 현재 상태**:
  1. **1단계**: 생활밀착형 근린상가(`SaeyeoulShop02·03` 우선, 이후 `04`).
  2. **2단계**: 신규 빌라 4종(`SaeyeoulVillaE01~H01`).
  3. **3단계**: 단독주택(신규 `SaeyeoulHouse05~07` + 기존 `01~04`·변형 경량 보강).
  - **현재 아무것도 착수하지 않았다.** 제작·생성기 수정·재빌드는 **사용자가 직접 착수를 지시할 때만** 시작한다.

---

## 3. 열린 결정과 인게임 확인 목록

**사용자 결정 대기**
- 맵 범위를 북쪽으로 1.5~2 km 옮길지(현재 높이맵 북단 금강교 36.4585°N, 남단 둔산 36.3295°N). 높이맵은 다른 PC에서 작업했다고 함 — 저장소 반영 여부 미확인.
- 석봉센터 북측동 3층 띠 색(`brown_panel` vs 준공 사진의 짙은 회색).

**게임 안에서 확인할 것**
- `5481768`·`57d2cee` 반영분 전 에셋 재가져오기(전부 `인게임 미확인`): 단독주택 변형 4종(`01B·01C·02B·03B`), 낮 발광 일괄 수정 10개 프로젝트 18종(근린상가 01, 빌라 A01~D01, 단독 01~03, 파란 지붕 공장 4종, 석봉센터, 신탄진IC 톨게이트, 엑슬루 105~108). 게임을 끄고 `ImportedData` 캐시에서 해당 에셋 항목을 지운 뒤 `cs2-import/<에셋>`에서 가져온다(아래 4절 규칙).
- 한국형 저밀도 구역 탭 아이콘(`coui://sintanjin/KR_LowResidential.svg`) 표시 여부.
- 빌라 C01·D01 유리 깜빡임·야간·LOD 전환 및 B01 필로티 안쪽 검은 벽·공동현관 이동 확인.
- 알파 컷아웃(빗물 자국 등 투명 칠 면)이 게임 셰이더에서 뚫리는지.
- 야간 조명: 석봉 실내 창, 공장 난백색 창(`×0.55`), 톨게이트 부스·차로 신호, 엑슬루 창, 단독·빌라·상가 실내 창.
- 톨게이트 도로 연결과 배치 방법(`Building` 프리셋 + Anarchy)은 인게임 미확인.
- uzacha 에셋과 같은 시간대·카메라로 나란히 비교(`reports/detail_gap_analysis.md`의 남은 P1·P2 판단 근거).
- 한국 주거 구역 등록 방식: `reports/korean_lowrise_zone_guide.md`(저밀도 주거로 재구성, 독립 ZonePrefab, 레벨 1~5 × lot 세트).

**인게임 사용자 검증 (2026-11-24)**

- 근린상가 01 (`SintanjinCornerShop01`, 이미지 1): 사용자는 인게임 디테일이 매우 아쉽고 발광이 너무 강하다고 평가했다.
- 빌라 B01 (`SintanjinVillaB01`, 이미지 2): 사용자는 전반 품질이 매우 훌륭하다고 평가했다. 출입구가 너무 길어 뒤쪽으로 옮겨 주차장과 맞추자는 의견을 남겼다. → 2026-11-28 반영(공동현관을 주차 후면 벽으로 이동), 인게임 재확인 필요.
- 단독주택 02(이미지 3)·01(이미지 4): 사용자는 두 에셋의 전반 품질이 매우 아쉽고 외벽 텍스처 디테일이 부족하다고 평가했다. 화분은 모델링에서 제외해 달라고 요청했다.
- 신탄진IC 톨게이트: 사용자가 인게임 차량 통과를 확인했다.
- 공통: 사용자는 전반적으로 문의 품질이 아쉽다고 평가했다. → 빌라 A01·B01·C01·D01은 2026-11-28 공용 문 헬퍼로 개선, 인게임 재확인 필요.

**인게임 사용자 검증 (2026-11-28, 단독주택 성장 테스트)**

- 단독주택 01~03: 중·근거리에서 모임지붕 능선·처마 끝이 흰 점선처럼 반짝이고, 02 지붕이 평평한 주황으로 보였다. 01(2×3)은 현관·테라스가 도로 옆을 봤다. 03 외부계단은 너무 하얗고 밋밋했고, 04 간판은 낮에도 과발광했으며(11-29 2차: 간판·등 발광 0으로 완전 제거) 옥상이 밋밋했다. → 2026-11-29 반영, 인게임 재확인 필요(재가져오기 전 `ImportedData` 캐시 삭제).
- 한국형 저밀도 구역(`KR_LowResidential`, 사용자가 인게임 구역 표시 성공): 아이콘을 바닐라 저밀도 주거 문법으로 다시 그리고(`icons/make_icon.py`), `SintanjinMapBuilder` 모드가 모드 폴더 `Icons/`를 `coui://sintanjin/`으로 노출한다. 로컬 프리팹 `ImportedData/KR_LowResidential/KR_LowResidential.Prefab`의 `UIObject.m_Icon`을 `Media/Game/Icons/ZoneNAResidentialLow.svg` → `coui://sintanjin/KR_LowResidential.svg`로 바꿨다(원본 `LocalLow/.../Cities Skylines II/_backup/`). `ThemeObject`는 GUID `6f24f89d…`(NA 테마로 추정) 그대로. 구역 탭 아이콘 인게임 미확인 — 아이콘이 비면 `Player.log`에서 `coui://sintanjin/` 등록 줄 확인.

### 알려진 한계

주인 결정(2026-11-29)으로 로드맵 작업 항목에 넣지 않고 한계로만 기록한다.

- **문 품질**: 공용 문 헬퍼(빌라)·통짝 방화문(단독)으로 개선했으나 CS2 시점·LOD에서 문 디테일은 여전히 아쉽다(11-24 공통 지적).
- **단독주택 외벽 텍스처 디테일**: 벽돌 3변형·노멀·줄눈 홈으로 보강했으나 근거리 외벽 디테일은 부족하다(11-24 단독 01·02 지적).
- 화분은 모델링하지 않는다(11-24 요청).

---

## 4. 작업 규칙

### Git
- 커밋은 `main`에 직접 하고 `origin main`으로 푸시한다. 기능 브랜치를 만들지 않는다. 커밋 메시지는 한국어.
- 커밋하지 않는 것: `cs2-import/`(생성물), `projects/*/work/_sign_cache/`, `projects/*/work/roadview_extra/`(저작권 사진), `.chrome-vr`, 워커 임시 기록(`work/kitext_*` 등).
- `cs2-kit`은 git subtree(squash)다. 원본 갱신: `git subtree pull --prefix cs2-kit https://github.com/nazunamoe/cs2-kit.git claude --squash`.

### 키트와 확장
- 원본 키트(`cs2kit.py`, `tools/`)는 고치지 않는다(업스트림 충돌 방지). 기능 추가는 `cs2-kit/local/kitext.py`(opt-in) — 베벨 `bevel_box`/`ax_bevel`, 개구부 옆면 `paint_reveal`, 칸 전체 UV `uv_cell`, 질감 `solid_weather`/`stone_trim`. 오염 띠 함수(`grime_band` 등)는 사용자가 싫어해 쓰지 않는다.
- 단색 칸·`K.paint()`는 텍스처 칸 가운데 절반만 늘여 쓴다. 글자·그림 칸은 `uv_full`/`uv_cell`로.
- 한국형 주거는 `reports/korean_housing_lessons.md` 25항(겹침 면 0, 계단 틈 0, 모서리 끊김 0, 쨍한 색 금지, 한글 간판 글꼴 등)을 지킨다.

### 낮 발광 기준 (2026-12-02 확정 · 신규·기존 에셋 공통)
CS2는 Emissive를 야간 전용으로 분리하지 않아 낮에도 하얗게 탄다(`reports/daytime_emissive_audit.md`·커밋 `5481768`, `57d2cee`). 앞으로 만드는 모든 새 에셋(새여울 상가·빌라·단독 포함)에도 아래 기준을 동일하게 적용한다.
- **외부 간판·등기구**: 가로/세로 간판, 투광기, 벽등, 현관등, 캐노피 등, LED 배너, 도어록 등은 모두 `emissive=None` (Emissive 값 0).
- **기능성 신호**: 톨게이트 차로 신호등(`sig_green_down`, `sig_red_x`)처럼 낮에도 켜져 있어야 하는 신호만 발광을 유지한다.
- **공장 창**: 차가운 주광색 대신 난백색 `(255, 224, 176)` × 0.55로 통일한다.
- **단독주택**: `no_ext_glow=True`를 기본으로 두고 실내 창 발광만 유지한다.

### 빌드·검증
- 완료 조건: `agent.py cycle --mode final` PASS(geometry·LOD·FBX) + 근접(눈높이) 렌더 확인 + `agent.py review`.
- 워커 결과는 총괄이 diff 크기·줄끝·범위 밖 변경을 보고 final을 직접 다시 돌린 뒤 커밋한다.
- 생성기를 고쳤으면 반드시 다시 빌드한다(생성기만 커밋되고 결과물이 옛 버전으로 남은 사례: 한국형 P1, 엑슬루 107·108).

### 결과물 배포와 게임 가져오기
- 빌드 후 `python tools/sync_cs2_import.py <이름 일부>`로 `cs2-import/<에셋>/`을 갱신한다(FBX·PNG만, 매번 새로 만듦, 끝에 알베도 검사). 뷰어는 `asset-viewer\sync_preview.bat <프로젝트>`.
- 게임 Asset Importer에서는 `cs2-import/<에셋>` 폴더 **하나만** 고른다. 프로젝트 폴더를 고르면 가짜 프리팹·같은 ID 중복 저장 오류가 난다(2026-11-18 석봉센터 2회).
- 같은 게임 세션에서 같은 에셋을 두 번 가져오지 않는다. 메시를 고친 뒤에는 게임을 끄고 `%USERPROFILE%\AppData\LocalLow\Colossal Order\Cities Skylines II\ImportedData\<캐시ID>\`의 해당 항목을 지운 뒤 가져온다.
- 프리셋: 6x6 이하 주거·상업은 `Spawnable (Growable)`(이름 `_L<레벨>_<너비>x<깊이>`), 6x6 초과(석봉 7x9, RailDepot 4x8)는 `Signature`. 구역 건물은 lot마다 레벨 1~5 세트가 있어야 레벨업 때 바닐라로 안 바뀐다.

### 오케스트레이션 (Orca)
- 총괄이 Orca CLI(`orchestration worker-start`)로 워커를 띄우고 `worker_done`을 받아 교차 검토한다. 구현한 워커가 자기 결과를 검토하지 않는다.
- 2026-11-19 사용: Antigravity `gemini-4-neon` high(단독·빌라), Codex `gpt-6.2-astra` low(kitext 적용 4워커).

### 다른 PC에서 작업 시작 절차
1. **최신 코드 받기**: 저장소 루트에서 `git pull origin main`.
2. **문서 읽기 순서**:
   1. `HandOff.md` (전체 현황·확정 방향·낮 발광 규칙·열린 결정)
   2. `reports/korean_housing_lessons.md` (한국형 주거 재발 방지 규칙 25항)
   3. 작업 대상에 따라 `reports/saeyeoul_streetview_improvement_plan.md`(새여울 후속 에셋), `reports/daytime_emissive_audit.md`(낮 발광 기준), `docs/asset_roadmap.md`(중장기 로드맵)
   4. 해당 프로젝트 폴더의 `STYLE_BRIEF.md`·`shape_notes.md`
3. **로컬 생성물 동기화 (`output/`·`cs2-import/`·뷰어는 커밋 제외)**:
   - `cs2-kit/tools/blender_path.txt`가 없거나 Blender 경로가 다르면 해당 PC의 `blender.exe` 경로로 맞춘다.
   - 게임에 넣거나 뷰어로 볼 에셋은 `cs2-kit/`에서 `python tools/agent.py cycle --project <프로젝트> --mode final`로 빌드한다(한글 간판 에셋은 한글 글꼴 `HMKMRHD`·`H2GTRE`·`H2HDRM`·`HMKMMAG` 필요).
   - 저장소 루트에서 `python tools/sync_cs2_import.py` (또는 `python tools/sync_cs2_import.py <이름 일부>`)를 실행해 `cs2-import/<에셋>/` 생성 및 알베도 검사를 마친다.
   - 뷰어 확인은 `asset-viewer\sync_preview.bat` (또는 특정 프로젝트 패턴 지정) 실행 후 `asset-viewer\run.bat`.
   - 한국형 저밀도 구역 아이콘이 필요하면 `cs2-kit/projects/korean-detached/icons/KR_LowResidential.svg`를 `cs2-import/ZoneIcons/`에 복사한다.
4. **인게임 재가져오기**: 게임을 종료한 상태에서 `%USERPROFILE%\AppData\LocalLow\Colossal Order\Cities Skylines II\ImportedData\`의 기존 에셋 캐시를 삭제한 뒤, Asset Importer에서 `cs2-import/<에셋>` 폴더 하나만 선택해 가져온다.
5. **새여울 로드뷰 사진이 필요할 때**: 원본 46장은 커밋 제외 경로(`cs2-kit/projects/korean-detached/work/roadview_extra/saeyeoul_20261202/`)에만 있어 다른 PC에는 없다. 2절 "새여울 커뮤니티센터 일대 로드뷰 분석"의 재수집 절차(`reports/saeyeoul_streetview_improvement_plan.md` 1.1절 좌표 + `cs2-kit/tools/naver_pano_view.py`)로 필요한 지점만 내려받아 사용한다.

---

## 5. 계획

**0단계 범위 확정** — 위 3절 결정 대기.

**1단계 뼈대**: 높이맵·자원맵 임포트, 금강·갑천 수원(`maps/sintanjin/MAP_GUIDE.md`) → 위성 오버레이 트레이싱 → 광역 교통축(경부고속도로, 신탄진IC, 회덕JC, 호남고속도로지선, 북대전IC, 경부선·고속선, 철도차량정비단, 국도 17호선) → 간선도로·산업단지 격자.

**2단계 파일럿 신탄진 1 km²**: 엑슬루·신탄진역·주변 상가·빌라로 스케일·프레임·구독 에셋 호환·부족 에셋 확인. 바닐라 역의 이질감이 크면 `신탄진역`을 앞당겨 제작.

**3단계 에셋**

| 구분 | 대상 | 상태 |
|---|---|---|
| 자체 제작 완료 | 엑슬루 12동, 공장 4종, 톨게이트, 석봉센터, 고속도로 소품 7종 | 완료 (`57d2cee` 낮 발광 수정분 인게임 미확인) |
| 주거·상가 1차 완료 | 신탄진형 단독 01~04 + 변형 4종(`01B·01C·02B·03B`), 다세대 빌라 A01~D01, 근린상가 01 | final/review PASS (`5481768`·`57d2cee` 인게임 미확인) |
| 새여울 후속 대기 | 생활밀착형 상가 `SaeyeoulShop02~04`, 신규 빌라 `SaeyeoulVillaE01~H01`, 신규 단독 `SaeyeoulHouse05~07` + 기존 단독 경량 보강 | 방향 확정 · **미착수** (1단계 상가 → 2단계 빌라 → 3단계 단독, 사용자 착수 지시 대기) |
| 랜드마크 대기 | 신탄진역, 한국타이어·KT&G 공장, 엑스포아파트 대표 동, 관평동 단지, 대학 본관, 신탄진휴게소(하이패스) | 구역 순서에 맞춰 하나씩 |
| 범용 대기 | 대학·R&D 커튼월(유리 깜빡임 회피: 패널+창 구성), 지식산업센터, 한국학교, 골목 소품(전봇대·전선) | 대기 |
| 구독 | 판상형 아파트, 필로티 빌라, 상가, 이마트, 주차장 | 호환 미확인 |

**4단계 구역 순서**: 신탄진 → 대덕산업단지(목상·문평) → 대덕테크노밸리(관평·송강, 캠퍼스) → 전민·문지 → 평촌·철도차량정비단·회덕·읍내동·경부고속도로 축 → 계족산·골프장.

**5단계 디테일링**: 한글 간판·데칼, 가로수, 하천 둔치, 방음벽, 전봇대·전선(한국 골목 인상의 핵심 — 건물 밖 소품).

### 구독 후보 에셋 (호환 미확인)

| 이름 | 용도 | 제작자 |
|---|---|---|
| KR Apartment Set | 판상형 아파트 | 의릴라 |
| CS Korean Style Piloti Villa Set | 필로티 빌라 | uzacha |
| Cities Shopping Town - Korean Commercial Building 2 | 근생 상가 | deokpal |
| CS Korean E-Mart | 대형마트 | uzacha |
| CS KR Parking Pack | 주차 데칼 | 미확인 |
| Apartment Plan (모드) | 아파트 단지 구획 | zacumyou |

참고: [나무위키 CS2 애셋 목록](https://namu.wiki/w/시티즈:%20스카이라인%20II/모드/애셋) · [Apartment Plan](https://github.com/zacumyou/ApartmentPlan) · [디시 한국형 아파트 에셋 정리](https://m.dcinside.com/board/citiesskyline/105876) · [CS2 Wiki 에셋 임포트](https://cs2.paradoxwikis.com/Assets:_Importing)

### 참고 보고서
- `docs/asset_roadmap.md` — 단기·중기·장기 에셋 로드맵(퀄리티 업·추가 제작, P1~P3; 2026-12-02 기준 단기 단독 변형 4종·전 에셋 낮 발광 일괄 수정은 `5481768`·`57d2cee`로 완료·인게임 미확인, 새여울 후속 방향은 아래 개선안 보고서 반영).
- `reports/saeyeoul_streetview_improvement_plan.md` — 새여울 커뮤니티센터 일대 23개 지점 로드뷰 46장 분석 및 상가 02~04·빌라 E~H·단독 05~07·기존 단독 경량 보강 계획(2026-12-02 방향 확정, 미착수).
- `reports/detail_gap_analysis.md` — uzacha 대비 디테일 차이 원인(재질 반응·폴리곤 배분·부지·알베도)과 P0~P2 권고.
- `reports/korean_lowrise_zone_guide.md` — 한국 주거 구역 등록 방식.
- `reports/korean_housing_lessons.md` — 한국형 주거 재발 방지 규칙 25항.
- `reports/daytime_emissive_audit.md` — 전 에셋 38종(114 Emissive PNG) 낮 발광 정량 점검 및 사용자 결정 항목 7건(2026-12-02 권장안 전부 반영 완료 `57d2cee`, 인게임 미확인).
- `maps/sintanjin_jeonmin/ROAD_LANE_GUIDE.md`, `SATELLITE_UPGRADE.md` — 차선 가이드·위성 오버레이(인게임 미확인).
