# 전체 영상 재현 프롬프트 (0.00s ~ 16.31s)

## 0. 원본 구조 요약
- 세로 9:16, 720x1280, 30fps, 16.31초.
- **좌우 분할 화면**: 왼쪽 360px / 오른쪽 360px. 같은 방에서 따로 찍은 영상을 나란히 붙임. 가운데 경계는 딱 잘린 직선.
- 카메라: 양쪽 모두 삼각대 고정, 가슴 높이 정면, 전신, 줌·팬·흔들림 없음.

| 구간 | 시간 | 내용 |
|---|---|---|
| 착장 1 | 0.00–8.83 | 왼쪽: 초록 맥시스커트 룩 (컷 2개) / 오른쪽: 초록 러플 스커트를 탑으로 입는 과정 (점프컷 11개) |
| 착장 2 | 8.83–12.27 | 두 사람이 제자리에서 한 바퀴 돌아 정면 포즈 |
| 엔딩 | 12.27–16.31 | 착장 2 마지막 프레임 정지 + 어둡게 + 가운데 인스타 로고 |

> 텍스트/스티커/로고는 AI로 생성하지 말고 **편집에서 얹으세요** (아래 6번 참고). AI가 만들면 글씨가 깨집니다.

---

## 1. 고정 요소 (모든 프롬프트 앞에 그대로 붙여넣기)

### [ROOM]
```
Locked-off static camera on a tripod at chest height, straight-on, full-body framing, vertical 9:16, no zoom, no pan, no shake. Room: back wall of dark reddish-brown vertical wood-grain veneer panels (walnut/mahogany tone). Floor: glossy light honey-oak laminate planks running from camera toward the wall, thin white baseboard. Top of wall: horizontal garland of green ivy leaves hung in shallow swags, small pink and pale-blue star stickers above it, a small round green wreath with a red ribbon bow at top center, and below it a string of round pastel felt-ball lights (pink, mint, baby blue, white) drooping in a gentle curve. Soft natural daylight from frame right, warm white balance, soft shadows.
```

### [ROOM-OUTFIT1-LEFT] (착장 1 왼쪽 화면 배경 추가)
```
Behind her at waist height on frame left: a white chest-of-drawers/cabinet with a black top surface and a small black wire grid organizer on it; at frame right edge a white door frame.
```

### [ROOM-OUTFIT1-RIGHT] (착장 1 오른쪽 화면 배경 추가)
```
Plain wood wall behind her; at the far right edge a thin white door frame; a tiny white rectangular sticker on the wall at head height on frame right.
```

### [ROOM-OUTFIT2] (착장 2 배경 추가)
```
At frame right: a white vertical window/door strip glowing with daylight, and a narrow white plastic multi-drawer storage tower with clear drawers on small black wheels, a small green mushroom-shaped lamp on top.
```

### [WOMAN A] 왼쪽 여자 (얼굴·체형 — 전 구간 동일)
```
Young East Asian woman, slim, long dark-brown hair to mid-back with a side part and soft waves framing the face, natural soft makeup, pink lips, small gold hoop earrings.
```

### [WOMAN B] 오른쪽 여자 (얼굴·체형 — 전 구간 동일)
```
Young East Asian woman, slim, long dark-brown hair to chest/mid-back with face-framing layers, natural soft makeup, small hoop earrings.
```

### 의상 사전 (색·위치 고정)
- **GREEN TOP** (오른쪽 여자): 채도 높은 라임/샤르트뢰즈 그린 새틴. 원래 스커트라 위쪽은 고무밴드로 주름잡힌 튜브(어깨끈 없음), 아래로 A라인으로 퍼지고 밑단에 러플 2단.
- **BROWN TROUSERS**: 다크 초콜릿 브라운, 하이웨이스트 와이드 팬츠, 바닥까지 끌리는 길이, 허리에 금속 버튼, 벨트고리.
- **BROWN BELT**: 다크브라운 가죽 벨트, 직사각형 금색 버클. 그린 탑 맨 윗단(가슴 위)을 가로로 감고, 버클은 가슴 중앙에서 약간 화면 오른쪽.
- **LAVENDER CARDIGAN**: 연보라(라일락) 가는 골지 니트 크롭 가디건, 긴 소매, 앞 열림.
- **PLUM BAG**: 진한 자주빛 갈색(옥스블러드) 가죽 호보/토트, 긴 어깨끈. 오른쪽 여자의 **오른쪽 어깨**(정면일 때 화면 왼쪽).
- **GREEN SHOES**: 올리브/모스 그린 스웨이드 로우탑 스니커즈, 흰 끈, 연한 밑창.
- **PINK FLORAL SKIRT**: 흰 바탕에 분홍 잔꽃무늬 2단 러플 미니스커트.

---

## 2. 착장 1 — 왼쪽 화면 (0.00–8.83s, 컷 2개)

### L1 · 0.00–4.13s
```
[ROOM] [ROOM-OUTFIT1-LEFT] [WOMAN A] She wears a fitted sage-olive green ribbed-knit camisole with thin spaghetti straps and a straight neckline, tucked into a chartreuse/lime-green satin bias-cut maxi skirt that falls to her ankles with soft A-line folds; black strappy open-toe heeled sandals. She stands centered, facing camera, weight on one leg.
0.0–0.6s: her right hand (frame left) is raised loosely near her shoulder in a relaxed fist, left hand resting on her hip, then the right hand drops to her chest.
0.6–3.6s: both hands on her hips (akimbo), elbows out, subtle sway, calm confident smile at camera, hair still.
3.6–3.9s: she lifts her right hand (frame left) beside her face and gives a small finger wave.
3.9–4.13s: she tucks that hand against her hair at her right ear, head tilting slightly.
```

### L2 · 4.13–8.83s
```
[ROOM] [ROOM-OUTFIT1-LEFT] [WOMAN A] same outfit (sage-olive ribbed cami, lime satin maxi skirt, black heeled sandals). She stands centered, body angled slightly toward frame right, both palms pressed together in front of her chest like a delighted clap/prayer pose, eyes looking up and to frame right with an excited "wow" expression, lips parted. Throughout 4.7s she keeps the hands together, gently bouncing her hands and tilting her head side to side, small happy smiles, no stepping.
```

---

## 3. 착장 1 — 오른쪽 화면 (0.00–8.83s, 점프컷 11개)
> 각 샷은 같은 위치·같은 구도에서 옷만 바뀐 상태로 시작하는 **하드컷**(전환 효과·모핑 없음). 따로 생성해서 붙이세요.

### R1 · 0.00–0.67s
```
[ROOM] [ROOM-OUTFIT1-RIGHT] [WOMAN B] She wears the lime-green satin tiered GREEN TOP as a strapless top over a PINK FLORAL SKIRT mini skirt, white crew socks, no shoes. She holds the BROWN TROUSERS by the waistband: at 0.0s dangling from her left hand (frame right) beside her body, then both hands lift the trousers by the waistband up in front of her body so the legs hang down to the floor covering her legs.
```

### R2 · 0.67–1.07s
```
[ROOM] [ROOM-OUTFIT1-RIGHT] [WOMAN B] The BROWN TROUSERS are already pulled up to her hips with both hands gripping the waistband at her sides, legs slightly apart; the GREEN TOP is bunched above it, pink skirt no longer visible; white socks. She tugs the waistband up to her waist, looking down at it.
```

### R3 · 1.07–1.63s
```
[ROOM] [ROOM-OUTFIT1-RIGHT] [WOMAN B] Wearing the GREEN TOP (strapless, gathered tube neckline, ruffled two-tier hem at the hips) untucked over the BROWN TROUSERS, white socks. Both hands smooth the satin over her belly and waist, she glances down then up at camera.
```

### R4 · 1.63–4.07s
```
[ROOM] [ROOM-OUTFIT1-RIGHT] [WOMAN B] Same GREEN TOP over BROWN TROUSERS, white socks.
1.63–2.3s: she holds the BROWN BELT by the buckle end in her right hand (frame left), the belt hanging vertically/diagonally down her front.
2.3–2.8s: she lifts the belt horizontally across her chest with both hands.
2.8–3.2s: she wraps it around the top edge of the green top at chest level and fastens it; gold buckle ends up slightly frame-right of center.
3.2–4.07s: she lets go, then pinches both sides of the ruffled hem and lifts/fluffs it outward, looking at camera.
```

### R5 · 4.07–4.67s
```
[ROOM] [ROOM-OUTFIT1-RIGHT] [WOMAN B] GREEN TOP with BROWN BELT at chest, BROWN TROUSERS, white socks. She holds the LAVENDER CARDIGAN by the shoulders in front of her chest and gives it a playful shake/flip, the sleeves flying out toward frame right and down.
```

### R6 · 4.67–5.20s
```
[ROOM] [ROOM-OUTFIT1-RIGHT] [WOMAN B] Same outfit. She is putting on the LAVENDER CARDIGAN: one sleeve already on, her other arm stretched straight out toward frame right sliding into the second sleeve, cardigan draped across her back.
```

### R7 · 5.20–5.90s
```
[ROOM] [ROOM-OUTFIT1-RIGHT] [WOMAN B] LAVENDER CARDIGAN worn open over the belted GREEN TOP, BROWN TROUSERS, white socks. She stands facing camera, arms relaxed at her sides, slight hip shift, soft smile.
```

### R8 · 5.90–6.33s
```
[ROOM] [ROOM-OUTFIT1-RIGHT] [WOMAN B] Same outfit, white socks, no shoes. Her left hand (frame right) holds the pair of GREEN SHOES up at chest height; the PLUM BAG hangs from her right hand/forearm (frame left) at hip level. She smiles at camera.
```

### R9 · 6.33–6.90s
```
[ROOM] [ROOM-OUTFIT1-RIGHT] [WOMAN B] Same outfit, one GREEN SHOE already on. She bends forward at the waist, hair falling forward, lifting her other foot (frame right) and pulling the second GREEN SHOE onto her heel with both hands.
```

### R10 · 6.90–8.10s
```
[ROOM] [ROOM-OUTFIT1-RIGHT] [WOMAN B] Full outfit: LAVENDER CARDIGAN open, GREEN TOP with BROWN BELT at chest, BROWN TROUSERS, GREEN SHOES, PLUM BAG on her right shoulder (frame left).
6.9–7.4s: her left hand reaches across her body over her right shoulder, settling the bag strap.
7.4–7.9s: both hands go up to her hair beside her ears, tucking the hair behind her ears.
7.9–8.1s: one hand comes down to straighten the cardigan front.
```

### R11 · 8.10–8.83s
```
[ROOM] [ROOM-OUTFIT1-RIGHT] [WOMAN B] Full outfit as R10. She stands facing camera, hands relaxed at her sides, bag on her right shoulder (frame left), gentle smile, tiny sway.
```

---

## 4. 착장 2 (8.83–12.27s) — 상세는 `outfit2/PROMPT.md`와 동일

### L3 · 왼쪽
```
[ROOM] [ROOM-OUTFIT2] [WOMAN A] Baby-pink loose open-knit cropped cardigan worn open, long flared sleeves covering half the hands; GREEN TOP style lime satin strapless tiered top; PINK FLORAL SKIRT two-tier ruffled mini skirt; white frilled crew socks; lemon-yellow chunky low-top sneakers; butter-yellow slouchy hobo bag on her RIGHT shoulder.
One continuous slow spin in place, clockwise seen from above:
0.0s left-facing profile, right hand touching the white cabinet edge on frame right → 0.0–0.5s turns to full back view → 0.5–1.3s holds back view, gentle hip sway, arms slightly out → 1.3–1.8s continues through right-facing profile, glancing over shoulder → 1.8–2.1s faces camera, head tilted, smiling → 2.1–2.6s covers her mouth with her left sleeve (frame right), shy giggle → 2.6–3.44s raises left hand beside her head (frame right) and waves, palm to camera.
```

### R12 · 오른쪽
```
[ROOM] [ROOM-OUTFIT2] [WOMAN B] LAVENDER CARDIGAN open, GREEN TOP with BROWN BELT at chest (gold buckle slightly frame right of center), BROWN TROUSERS, GREEN SHOES, PLUM BAG on her RIGHT shoulder.
One continuous slow spin in place, counter-clockwise seen from above (mirror of the left woman):
0.0s three-quarter back view turned toward frame right, arms slightly out → 0.0–0.4s full back view → 0.4–1.3s holds back view, relaxed sway, bag on frame-right side of her back → 1.3–1.8s continues through left-facing three-quarter view, looking back at camera, bag swinging to front → 1.8–2.1s faces camera, right hand (frame left) out low beside hip, palm down → 2.1–3.44s raises left hand (frame right) beside her face near her ear and gives a small cute wave, soft smile.
```

---

## 5. 엔딩 (12.27–16.31s, 약 4초) — AI 생성 불필요, 편집으로
- 착장 2의 **마지막 프레임을 정지**시킴 (사람 움직임 없음).
- 화면 전체 밝기를 약 40%로 어둡게 (검정 오버레이 약 60%).
- 화면 정가운데(좌우 경계선 위, 세로 약 48% 위치)에 인스타그램 아이콘(둥근 사각 카메라 모양, 지름 약 화면 폭의 9%).
  - 0.0s 흰색 → 0.4s부터 인스타 그라데이션(주황→핑크→보라)으로 바뀜 → 약 2.3s에 다시 흰색 → 끝까지 흰색.
- 아이콘 바로 아래 흰색 굵은 산세리프 대문자 `@GOWEAR.TRANG_` (작게).

---

## 6. 편집 오버레이 (0.00–12.27s)
- **상단 텍스트 (0–8.83s만)**: 흰색 이탤릭 손글씨풍 폰트, 화면 위 약 5% 높이.
  - 왼쪽 화면 가운데: `right ✅` (초록 체크 이모지) / 그 아래 줄 `a skirt`
  - 오른쪽 화면 가운데: `wrong ❌` (빨간 X 이모지) / 그 아래 줄 `a top`
- **가운데 상단 스티커 (0–8.83s)**: 좌우 경계선 위, 화면 상단 3~12% 높이에 작은 전신 누끼 사진 — 오른쪽 여자가 GREEN TOP + BROWN TROUSERS 입은 모습.
- **인스타 워터마크** (흰 인스타 아이콘 + 그 아래 `@GOWEAR.TRANG_`):
  - 0.00–5.20s: 왼쪽 화면 왼쪽, 세로 약 22% 위치 (허리 높이).
  - 5.20–12.27s: 오른쪽 화면 오른쪽 위, 세로 약 9% 위치.

---

## 7. 공통 네거티브 프롬프트
```
morphing, warping, melting, flickering, face changing, identity drift, clothing changing color or shape, garment fusing with body, extra limbs, extra fingers, merged hands, bag switching shoulders, objects appearing or disappearing mid-shot, background changing, camera movement, zoom, pan, shake, crossfade, dissolve, transition effects, text, watermark, logo, subtitles, blur, low resolution, slow motion
```

---

## 8. 오차를 최소로 만드는 제작 순서 (중요)
1. **샷 단위로 따로 생성**: 위 L1, L2, L3, R1~R12를 각각 하나의 영상으로 생성 (16개). 한 번에 16초짜리를 만들면 반드시 옷이 섞이거나 모핑이 생깁니다.
2. **Image-to-Video**: `frames/` 폴더의 각 샷 시작 프레임을 시작 이미지로 사용 (샷 이름과 시간이 파일명에 있음). 사람 얼굴 일관성을 위해 같은 인물 레퍼런스를 매번 지정.
3. 각 결과를 위 시간표 길이에 맞게 잘라서 **하드컷**으로 이어붙이기 → 왼쪽/오른쪽을 360px씩 나란히 배치.
4. 6번 오버레이와 5번 엔딩은 편집 툴(CapCut 등)에서 추가.
5. 원본 오디오가 있다면 원본 음악을 그대로 깔기.
