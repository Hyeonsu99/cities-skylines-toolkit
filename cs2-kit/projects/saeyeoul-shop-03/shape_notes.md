# 새여울 근린상가 03 수정

기준 커밋은 `d320132559a58003694dd87f273ddd81b0e35ed2`다. 치수는 [수정 방향서](../../../reports/saeyeoul_revision_direction.md)의 유형 설계값이다.

- 백회 0.16×0.30 m 타일, 창대 하단 물자국과 보수 타일을 적용했다. 2층 샷시 8칸의 프레임은 1층 외피 기준 0.130 m 뒤, 3층 창대는 벽 밖 0.042 m다. 2층과 3층 우측 창을 안쪽으로 옮겨 돌출판과 0.18 m 이상 띄웠다. 세 점포 기단과 어닝을 구분하고 3층 주벽에는 가로 광고를 두지 않았다.
- 좌후방 1.35 m 폭 코어에는 0.95×2.10 m 후면 철문과 0.60×0.95 m 채광창 두 장이 있다. 2·3층 후면 실외기 사이 2.85 m, 공용 냉매관 1열, 지상 방범창과 오른쪽 홈통을 적용했다. 1층 오른쪽 실외기 두 대의 피치는 0.85 m이며 가스 계량기 두 개 피치는 0.38 m다.
- 기본형과 셔터형의 뒤 선홈통은 Ø0.100 m, 관 바깥면에서 벽까지 0.050 m(관 중심 0.100 m), 브래킷 중심 간격 1.80 m다. 수직 하향 토출과 회색 sRGB (121,123,119)를 적용했다.
- 높이 10.00 m 파라펫 안쪽에 1.80×2.10×1.45 m 공용 계단실을 배치했다. 계단실 상단 z=10.48 m, 방수층 배수구 두 곳의 이격은 9.76 m다. 낮은 옥탑 치수에 맞춰 점검문 높이 1.19 m를 사용했다.
- 헤어 3.05×0.62 m, 김밥 3.69×0.72 m, 부동산 3.60×0.70 m. 부동산 주 글자 돌출 0.025 m, 김밥·부동산 세로판 사이 0.28 m. 복도 안내 2.45×0.24 m, 부동산 시트 2.05×0.48 m다. LOD1부터 인쇄를 쓰고 LOD2에서 가로 간판 3개와 옥탑 상단을 유지한다.
- 선택형 셔터는 주 출입문 오른쪽의 쇼윈도 두 장 대신 2.47×1.93 m 셔터와 2.05×0.48 m 매물 시트를 둔다. 기본형과 같은 이름으로 내보내므로 한 번에 한 옵션을 선택한다. `cs2-kit/`에서 PowerShell로 재현한다.

```powershell
$env:SAEYEOUL03_SHUTTER='1'
python tools/cycle.py --project saeyeoul-shop-03 SaeyeoulShop03_cs2.py --out work/revision-shutter --mode final --label revision-shutter
Remove-Item Env:SAEYEOUL03_SHUTTER
```

실제 가져오기용 생성은 `agent.py cycle --project saeyeoul-shop-03 --generator SaeyeoulShop03_cs2.py --mode final`을 선택한 옵션으로 한 번 실행한다. 환경 변수를 비우면 기본형, `SAEYEOUL03_SHUTTER=1`이면 셔터형이다. 두 옵션은 같은 프리팹 ID를 사용한다. 통합 시 선택한 빌드만 `output/SaeyeoulShop03_L1_2x2`에서 동기화하고 `cs2-import/SaeyeoulShop03_L1_2x2` 폴더 한 개를 Asset Importer에서 선택한다.
