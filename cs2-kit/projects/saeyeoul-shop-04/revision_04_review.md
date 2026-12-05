# 새여울 상가 04와 단독 04 변경 검토

기준은 착수 전 가져온 `origin/main`의 `d320132559a58003694dd87f273ddd81b0e35ed2`다. 두 생성기와 원본을 같은 작업 트리에서 각각 빌드했다. 주간 전후 이미지에는 기존 눈높이 렌더러의 같은 카메라, 초점거리, 조명과 노출을 사용했다.

## SaeyeoulShop04

- 정면과 우측은 중회색 판석과 어두운 화강석 하단으로 구분했다. 판석 1.15 × 0.775 m, 줄눈 폭 9 mm, 화강석 0.64 × 0.60 m 모듈이다. 좌·후면은 미장으로 통일했다.
- 후면 왼쪽에 계단실 창 0.65 × 0.95 m 3개, 3.10 m 수직 피치와 0.98 × 2.11 m 방화문을 배치했다. 오른쪽 주방 문과 중심 거리는 13.48 m다. 주방 덕트 단면 0.38 × 0.32 m, 벽 이격 0.12 m, 가장 가까운 창 가장자리와 0.83 m 간격으로 옥상 헤드에 연결했다. 좌측 방범창, 루버 2개, 계량기 2개와 우측 기존 실외기 3대의 관 덮개를 넣었다.
- 옥상에 2.80 × 3.10 × 1.65 m 계단실, 0.65 × 0.50 × 0.60 m 덕트 헤드, 1.20 × 1.00 × 1.10 m FRP 탱크, 배수구 2개를 뒀다. 좌후방에 0.22 × 0.85 × 0.10 m 패널 2매를 0.34 m 피치로 배열하고 Ø0.09 × 1.90 m 지주, 0.42 × 0.42 × 0.16 m 받침, 2단 브래킷과 Ø0.03 m 케이블을 붙였다. 공개 홍보 이미지의 패널·지주·케이블 배치만 참고해 자체 제작했다. [160955 공개 이미지](https://modscontent.paradox-interactive.com/cities_skylines_2/8305fde7-e796-407e-8cd5-67d8dea608ef/content/covers/cover_2.jpg)
- 정면/우측 닭갈비 8.35 × 1.12 m / 7.20 × 1.12 m와 32 mm 입체 글자, PC 7.80 × 0.82 m / 6.60 × 0.78 m와 정면 25 mm 입체 글자를 적용했다. 코너 닭갈비 판은 금속 세로 접합부를 공유한다. 분식 5.60 × 0.80 m, 운동실 6.80 × 0.75 m, 양면 돌출판 3개, 개구부 아래 PC 띠 2개와 공용 입구 안내를 배치했다. 4층 광고와 옥상 광고는 0개다. 우측 0.48 × 0.97 m 입간판의 가장 바깥은 x 약 9.89 m다. 중심 보정 전 생성기 좌표에서 3×2 필지 우측 끝 x 약 12.27 m까지 약 2.38 m 여유가 있다. `SAEYEOUL04_MENU=0`으로 제외한 별도 OBJ 시험에서 MAIN만 138 tris 감소했다.
- 지정색 실측 RGB 중앙값은 판석 156/155/148, 판석 줄눈 133/132/126, 화강석 96/91/88, 파라펫 타일 148/147/143, 미장 141/142/137, 방수 107/113/115, 탱크 165/158/139, 안테나 패널 167/170/169다. 화강석 하단 Y′ 83.8은 중앙보다 8 낮다.
- 입체 글자는 MAIN에서만 쓰고 LOD1에는 세 돌출판과 인쇄를 유지했다. LOD2는 양면 닭갈비·PC 대표판, 계단실·물탱크 매스를 유지한다. MAIN은 기준 대비 +1.31%, LOD1은 +7.70%, LOD2 몸체+창은 426 tris다. 늘어난 형상은 근접에서 보이는 간판 체결부, 정면 7열 환기 그릴의 테와 살대, 냉매관·응축수관·선홈통, 배기 물끊기와 옥상 설비에 썼다.

## SintanjinHouse04

- 벽돌 및 세워쌓기 인방, 0.23 × 0.075 m 모듈과 가로 11 mm·세로 9 mm를 유지했다. 벽돌 면 RGB 중앙 122/81/71 → 128/83/70, 모르타르 176/175/174 → 132/125/117, 줄눈 Y′ 중앙 175.1 → 125.7이다. 벽돌 Y′ P10/P50/P90은 77.3/91.3/103.4다. 지면에서 0.23–0.30 m 범위로 감쇠하는 MAIN 기단 습윤 시험을 적용했다. 하단 0.12 m 벽돌 Y′ 중앙은 83.3이다. 0.06 m 창대 양끝 아래 0.12 m 폭의 빗길을 0.46/0.56 m 길이로 감쇠시켰다.
- 원본의 상가 전화 문구를 지우고 돌모루 철물·건재와 달보리로 바꿨다. 후속 근접 렌더에서 걸린 상호와 메뉴의 겹침은 상호를 줄여 해소했다. 비교의 기준 이미지는 기준본 간판을 담고 있다. MAIN은 빗길 영역에서 기존 벽면만 분할했으며 지붕, 창과 문의 배치는 기존과 같다.
- 04 진입점에서 생성한 아틀라스 인스턴스만 수정했다. `detached_core.py`의 단독 01·01B·01C·02·02B·03·03B 진입점, `villa_core.py` 및 `shop_core.py` 사용 경로를 확인했다. 공용 파일은 그대로여서 형제 에셋 재빌드는 생략했다.

## d320132 1–3절 재대조

| 항목 | 방향서 기준 | 이번 반영 및 확인 |
|---|---|---|
| 상가 중회석·기단 | 판면 RGB 156/155/148, 줄눈 133/132/126, 화강석 96/91/88, 하단 0.18 m Y′ −6~12 | 세 RGB 중앙값 일치. 판석 1.15 × .775 m, 석재 줄눈 9 mm. 화강석 .64 × .60 m, 하부 턱 Y′ −8.0. 정면 환기구 위 폭 .12 × 높이 .29 m 흔적 3개, 변화 최대 −9.96. |
| 파라펫·방수 | 파라펫 RGB 148/147/143, 줄눈 Y′ 125–130, 코핑 아래 −6~10, 옥상 RGB 107/113/115 | 중앙 RGB 일치, 줄눈 Y′ 125.9, 코핑 하부 최대 −8. 코핑 75 mm, 외측 43 mm 내밈. 배수구 2개 직경 .15 m, 15.55 m 이격 및 직경 .68 m 흐림 테두리. |
| 후면·좌측 미장 | RGB 141/142/137, Y′ P10~P90 128–154, roughness .68–.82, 보수 .30–.70 m | RGB 오차 0/0/0, Y′ 136.4–146.4, gloss .18–.32. 후면 .60 × .46 m와 .50 × .68 m, 좌측 .48 × .39 m 위치 보수. |
| 후면 주방·계단실 | 덕트 .38 × .32 m, 벽 .12 m·창 ≥.60 m, 상단 물끊기와 Y′ −12, 창 .65 × .95 m 3개, 서비스문 2개 | 창 여유 .83 m, 문 간격 13.48 m. 배기 상부 .56 m 물끊기와 접은 하단, 인접 벽 폭 .20 × 높이 1.04 m 빗길. BaseColor 적용 최대 −11.99. 계단 창 3.10 m 피치, 도장 방화문 RGB 88/94/90. |
| 측면 생활 설비 | 실외기 3대, .96/.82 m 피치, 냉매관 .06–.08 × .035–.05 m, 선홈통 Ø.09–.11·이격 .04–.06·브래킷 1.6–2.0 m | 실외기 본체 .82 × .575 × .325 m, 덮개 .070 × .045 m, 연결 배수관과 하향 토출, 선홈통 Ø.10·이격 .05·피치 1.80 m. 실외기/그릴/덮개/선홈통 입력 RGB 각각 162/164/157, 76/79/77, 169/166/154, 121/123/119. 좌측 루버 .50 × .35 m 2개, 계량기 .38 m 피치, 방범창 1개와 .030 m 테. |
| 옥상 설비 | 2.80 × 3.10 × 1.65 m 계단실, .65 × .50 × .60 m 덕트 헤드, 1.20 × 1.00 × 1.10 m 탱크, 안테나 2매 | 지붕 장비 본체 규격 적용, 탱크 점검구와 배수관 추가. 배수구·탱크·안테나 사이 옥상 통로 확보. 안테나 구조와 배치는 4.1절 적용. |
| 가로·코너판 | 닭갈비 8.35/7.20 m, PC 7.80/6.60 m, 분식 5.60 m, 운동실 6.80 m, PC 2F 글자 크기 65–75% | 판 위치와 치수를 위 상세대로 적용, 2F 글자 높이와 너비를 70%로 보정. 음식점·PC·운동실 각 지정 팔레트와 돌출판을 맞췄다. 가로판 테에 MAIN 체결구 추가. |
| 돌출판·시트·입간판 | 돌출 .35–.60 m, H 1.60/1.60/1.55, 간격 ≥.55 m, PC 띠 6.50×.42 / 6.00×.40 m, 입간판 선택 | 0.56 m 돌출, 가장 짧은 판간 빈 공간 1.23 m, 양면 인쇄, 지정 띠 적용. 입간판 켬/끔의 차이는 MAIN 138 tris다. |
| 단독 창대·재질 | RGB 벽돌 128/83/70, 모르타르 132/125/117, 창대 양끝 Y′ −6~12 | 두 RGB 중앙값 일치. 기존 창대 위치에서 MAIN 벽돌 표면 UV를 분할해 왼쪽/오른쪽 빗길 최대 −8.98/−11.00. 그을음·빗길은 원래 벽면과 같은 평면에 굽고 별도 중첩 면은 쓰지 않았다. |

보수 패치와 흐름은 방향서의 지정 위치와 개수로 제한했다. 각 장의 마스크 폭과 길이는 모델 좌표 기준이며 전체 외장 대비 노화 면적 비율과 실제 보도·시야, 게임의 LOD 전환과 시간대별 화면은 이 작업 범위에서 미측정이다.

## 검증

| 대상 | MAIN / LOD1 / LOD2 본체 tris 전 → 후 | 후 Win tris | COPLANAR / WIN_BLOCKED | final / review | 알베도 경고 |
|---|---|---:|---|---|---:|
| SaeyeoulShop04 | 23,318 / 6,834 / 188 → 23,624 / 7,360 / 204 | 222 | 0 / 0 | PASS / PASS | 0 |
| SintanjinHouse04 | 8,494 / 2,738 / 82 → 9,270 / 2,738 / 82 | 82 | 0 / 0 | PASS / PASS | 0 |

최종 `gate.json`은 두 대상 모두 오류 0, FBX·LOD·형상·시각 검토 PASS다. LOD 실루엣 검사 단계당 64뷰 중 실패 0. Shop04의 MAIN/LOD1/LOD2 최대 오차는 0/0/0.001%, House04는 0.029/0.018/0%다. MAIN·LOD1 2048², LOD2 512² Emissive 채널 최대는 상가 전체 0/0/0, 단독 실내 창 포함 100/100/94이고 창과 패딩을 제외한 외부는 0/0/0이다. 정면(카메라 z=1.6 m)·코너·후면·옥상, 상가 간판·배기 근접, 단독 창대 근접 및 양쪽 LOD 정사영을 확인했다. 비교 렌더는 주간 고정 설정이다. CS2 에디터·일반 세이브·동기화·캐시는 통합 이후 범위다.

## 재현

기준 출력은 이 작업 트리의 각 프로젝트 `work/revision04-before/<asset>`에 보존했다. 아래에서 프로젝트 이름, 생성기, 에셋 폴더를 두 대상에 맞춰 바꾼다.

```powershell
# cs2-kit에서
python tools/agent.py --json cycle --project saeyeoul-shop-04 --generator SaeyeoulShop04_cs2.py --mode final --brief
python tools/agent.py --json cycle --project korean-detached --generator sintanjin_house_04_cs2.py --mode final --brief
# 저장소 루트에서
$shop = 'cs2-kit/projects/saeyeoul-shop-04'
$asset = 'SaeyeoulShop04_L1_3x2'
$blender = 'C:/Program Files/Blender Foundation/Blender 5.2/blender.exe'
python "$shop/revision_views.py" $blender saeyeoul-shop-04 before --source "$shop/work/revision04-before/$asset"
python "$shop/revision_views.py" $blender saeyeoul-shop-04 after
python "$shop/revision_samples.py" "$shop/work/revision04-before/$asset" "$shop/output/$asset"
python tools/albedo_check.py $asset
python cs2-kit/tools/render.py "$shop/output/$asset" --views iso,lod1,lod2 --size 700x500 --no-cache -o "$shop/previews/revision_04/after_lod.png"
```

## 통합 파일과 전후 PNG 전체 경로

`previews/revision_04/`와 단독 기본 미리보기는 기본 ignore 대상이므로 통합 시 필요한 파일만 명시한다. 아래는 현재 워커 작업 트리의 파일 37개다.

```text
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\SaeyeoulShop04_cs2.py
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\building_spec_SaeyeoulShop04.yaml
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\surface_weather_04.py
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\revision_samples.py
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\revision_views.py
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\revision_04_review.md
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\previews\SaeyeoulShop04_L1_3x2.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\previews\SaeyeoulShop04_eye_level.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\previews\SaeyeoulShop04_corner.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\korean-detached\sintanjin_house_04_cs2.py
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\korean-detached\previews\SintanjinHouse04_L1_2x2.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\korean-detached\previews\revision_04\after_corner.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\korean-detached\previews\revision_04\after_front.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\korean-detached\previews\revision_04\after_lod.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\korean-detached\previews\revision_04\after_rear.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\korean-detached\previews\revision_04\after_roof.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\korean-detached\previews\revision_04\after_sills.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\korean-detached\previews\revision_04\before_corner.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\korean-detached\previews\revision_04\before_front.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\korean-detached\previews\revision_04\before_lod.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\korean-detached\previews\revision_04\before_rear.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\korean-detached\previews\revision_04\before_roof.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\korean-detached\previews\revision_04\before_sills.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\previews\revision_04\after_corner.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\previews\revision_04\after_exhaust.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\previews\revision_04\after_front.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\previews\revision_04\after_lod.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\previews\revision_04\after_rear.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\previews\revision_04\after_roof.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\previews\revision_04\after_sign.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\previews\revision_04\before_corner.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\previews\revision_04\before_exhaust.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\previews\revision_04\before_front.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\previews\revision_04\before_lod.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\previews\revision_04\before_rear.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\previews\revision_04\before_roof.png
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\previews\revision_04\before_sign.png
```

## 로컬 검증 로그

```text
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\output\SaeyeoulShop04_L1_3x2\_check\gate.json
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\output\SaeyeoulShop04_L1_3x2\_check\report.json
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\work\logs\last_cycle.log
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\work\revision04-samples.log
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\work\revision04-albedo.log
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\work\revision04-views.log
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\saeyeoul-shop-04\previews\lod_check\SaeyeoulShop04_L1_3x2\lod_check.json
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\korean-detached\output\SintanjinHouse04_L1_2x2\_check\gate.json
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\korean-detached\output\SintanjinHouse04_L1_2x2\_check\report.json
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\korean-detached\work\logs\last_cycle.log
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\korean-detached\work\revision04-samples.log
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\korean-detached\work\revision04-albedo.log
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\korean-detached\work\revision04-views.log
C:\Users\johye\orca\workspaces\CitiesSimulator\saeyeoul-revision-04\cs2-kit\projects\korean-detached\previews\lod_check\SintanjinHouse04_L1_2x2\lod_check.json
```

자동 갱신된 상태 파일, 출력물, 참고 사진, 실험 로그 및 임시 파일은 통합 목록에서 제외했다.
