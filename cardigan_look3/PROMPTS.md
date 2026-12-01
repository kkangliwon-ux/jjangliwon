# 가디건 기본착장 vs LOOK 3 — WEARING vs STYLING 키프레임 프롬프트

원본: "3 ways to wear cardigan" (720×1280, 30fps, 16.5초). 4fps 컨택트 시트: `ref_contact_4fps.jpg`

## 1. 원본 분석 (측정값)

| 구간 | 시간 | 내용 | 편집 |
|---|---|---|---|
| 기본착장 | 0.1–0.7s | 흰 탱크 + 단추 다 푼 가디건 + 벨트 + 아이보리 미니 + 부츠 | 0.1s 컷 |
| LOOK 3-① | 8.83–10.0s | (블랙 튜브탑으로 바뀐 상태) 맨 아래 단추 2개 잠그기 | 8.83s 점프컷 |
| LOOK 3-② | 10.0–11.2s | 맨 위 양쪽 모서리를 목 뒤로 넘겨 첫 단추를 뒷목에 잠그기(홀터) | 연속 |
| LOOK 3-③ | 11.2–12.93s | 등 클로즈업: 키홀 아래에 땡땡이 스카프 끼워 리본 묶기 | 11.2s 컷, 내부 점프컷 2개 |
| LOOK 3-④ | 12.93–16.0s | 선글라스(머리 위)·은색 후프·블랙 반달백, 돌아서 뒤태 보여주기 | 12.93s 점프컷 |

| 항목 | 값 |
|---|---|
| 가디건 | 옥스블러드 브라운 #3A2027, 케이블 니트 크루넥, 길이 52cm, 흰색 4구멍 단추 **7개** |
| 이너 | 기본: 오프화이트 골지 탱크 #ECEAEE / LOOK 3: 블랙 튜브탑 #141216 (벨트 위 3cm까지) |
| 벨트·스커트 | 다크 초콜릿 가죽 벨트 3.5cm, 건메탈 버클 / 아이보리 크로커 엠보 미니 #E3D8CE, 38cm |
| 다리 | 모카 시스루 스타킹 #6B4540 (뒷솔기), 블랙 니하이 부츠 #0E0A0C |
| LOOK 3 뒤태 | 뒷목 단추 1개, 물방울 키홀(폭 14cm), 키홀 끝에 스카프 고리 → 리본, 꼬리는 스커트 중간까지 |
| 스카프 | 흰 실크 #F4F3F6 + 검정 도트 7mm, 폭 8cm, 길이 약 140cm |
| 공간 | 연회색 벽 #D3CED0(아래로 갈수록 살짝 어두움), 흑백 줄무늬 쉐기 러그, 정면 소프트 라이트 |

분할 화면 기준 위치 (y = 위에서부터 %): 머리 끝 13% · 벨트 46.5% · 스커트 밑단 63.5% · 부츠 바닥 92% · 벽-바닥 경계 80%

- 원본 기본착장의 진주 목걸이는 규칙대로 뺐습니다.
- 원본은 LOOK 3 동안 벨트가 잠깐 안 보이지만, 연결을 위해 계속 차고 있게 했습니다.

## 2. 키프레임 (6장)

| # | 오른쪽(STYLING) 상태 | 원본 기준 |
|---|---|---|
| KF1 | 양쪽 동일 기본착장 | 0.4s |
| KF2 | 스냅: 블랙 튜브탑, 아래 단추 2개 잠그는 중 | 9.3s |
| KF3 | 맨 위 양쪽 모서리를 귀 높이로 들어 목 뒤로 넘기는 중 | 10.9s |
| KF4 | 뒤돌아 섬, 키홀 끝에 스카프 끼우고 양 끝 당기는 중 | 12.1s |
| KF5 | 리본 완성, 팔 내림 | 12.7s |
| KF6 | 스냅: 선글라스·후프·반달백, 어깨 너머로 돌아봄 | 13.6s |

**넣는 이미지**
- KF1: `@image1` = 모델 레퍼런스 (한 사람만, 글자 없이 자른 것)
- KF2–KF6: `@image1` = 직전 키프레임 결과, `@image2` = 모델 레퍼런스
- 결과마다 왼쪽 모델이 바뀌지 않았는지 확인 → 바뀌었으면 KF1의 왼쪽 절반을 합성해서 고침 (크레딧 0)

**영상 클립 계획 (키프레임 확정 후 프롬프트 작성)**

| 클립 | 이미지 | 내용 | 길이(안) |
|---|---|---|---|
| A | KF1 → KF2 → KF3 | 스냅으로 튜브탑 → 단추 2개 잠금 → 목 뒤로 넘김 | 4초 |
| B | KF3 → KF4 → KF5 → KF6 | 뒤돌기 → 스냅(스카프) → 리본 → 스냅(액세서리) → 돌아보기 | 6초 |

## 3. 키프레임 프롬프트 (Seedream 5.5, 9:16, 2k)

### KF1 — 0.0s 기본착장 (마스터) (2,603자)
```
Photoreal vertical 9:16 split-screen fashion still, 2k. Locked tripod at hip height, level and frontal, deep focus, full bodies from head to boot soles, nothing cropped. Two equal side-by-side panels, no divider line: the same woman twice, same room, same light. @image1 = identity reference: use the woman from @image1 for face and body only; ignore her outfit, jewellery, background and any text. Hair loose as in @image1. y = % of frame height from the top, x = % of frame width.

ROOM: seamless pale cool-grey matte wall (#D3CED0), slightly darker toward the lower corners; no baseboard, outlets, art or furniture. The wall meets the floor in one straight horizontal line at y=80%. Floor: low shaggy rug with irregular horizontal black (#141214) and off-white (#E4E0E0) brushstroke streaks. Soft even frontal daylight, 5200K, low contrast, only soft contact shadows under the boots. Top 10% of the frame is plain wall.

OUTFIT (both women, identical), inner to outer, top to bottom: off-white (#ECEAEE) fine-rib cotton scoop-neck tank, tucked in. Over it an oxblood-brown (#3A2027) fine cable-knit crew-neck cardigan, fitted, 52cm long, long sleeves ending at the wrist bone, 2cm ribbed neckband, cuffs and hem, seven 1.5cm white (#F2EEF0) four-hole buttons down the centre front; worn fully UNBUTTONED, the two fronts hanging straight down 10cm apart, hem at the upper hip (y=51.5%). A 3.5cm dark-chocolate (#2A171B) leather belt, square gunmetal buckle centred, just below the navel (y=46.5%). Ivory (#E3D8CE) croc-embossed faux-leather straight mini skirt, low-rise, 38cm long, hem at the upper thigh (y=63.5%), soft satin sheen. Sheer mocha-brown (#6B4540) 20-denier tights. Black (#0E0A0C) smooth-leather knee-high boots, straight shaft ending 3cm below the kneecap, round toe, 4cm block heel. Tiny pearl stud earrings.

LEFT PANEL - WEARING: centred at x=25%, head top y=13%, boot soles y=92%. She stands square to camera, weight even, arms relaxed at her sides, hands beside the thighs, calm face, eyes to camera.
RIGHT PANEL - STYLING: centred at x=75%, same scale and floor line, the same pose and the same outfit as the left woman.

PHYSICS: the open cardigan fronts hang vertically under gravity; soft matte knit with clear cable texture; the skirt is stiff and keeps its straight shape; faint sheen of the tights on the knees; all four boots flat on the rug.

AVOID: text, logos, watermark, divider line, buttoned cardigan, cardigan worn backwards, necklace, bracelet, bare midriff, extra people, the two women looking different, warped hands, extra fingers, cropped boots, plastic skin.
```

### KF2 — 튜브탑 + 아래 단추 2개 (2,572자)
```
Photoreal vertical 9:16 split-screen fashion still, 2k. @image1 = the previous frame: keep its room, camera, framing, light, scale and the ENTIRE LEFT PANEL exactly; change only the RIGHT woman as written. @image2 = identity reference: use the woman from @image2 for face and body only; ignore her outfit, jewellery, background and any text. Two equal panels, no divider line. y = % of frame height from the top, x = % of frame width.

ROOM (unchanged): seamless pale cool-grey matte wall (#D3CED0), wall-floor line at y=80%, low shaggy rug with horizontal black (#141214) and off-white (#E4E0E0) streaks, soft even frontal daylight 5200K.

LEFT PANEL - WEARING (unchanged, frozen): centred at x=25%, head top y=13%, boot soles y=92%, standing square to camera, arms relaxed at her sides. Off-white scoop-neck tank tucked in; oxblood-brown (#3A2027) cable-knit crew-neck cardigan, seven white buttons, fully UNBUTTONED, hem y=51.5%; dark-chocolate leather belt, gunmetal buckle, y=46.5%; ivory croc-embossed mini skirt, hem y=63.5%; sheer mocha tights; black knee-high boots; pearl studs.

RIGHT PANEL - STYLING: centred at x=75%, same scale and floor line, facing camera. Inner to outer:
- The white tank is GONE. She now wears a black (#141216) matte stretch-jersey strapless tube top: straight top edge across the upper bust (y=33%), lower edge 3cm above the belt (y=44%), a 3cm strip of bare skin between it and the belt, skin-tight, no straps.
- The same oxblood cardigan, now with only the LOWEST TWO buttons fastened (y=47.5% and y=50.5%); the five buttons above stay open, so the fronts part into an inverted V from the neckband down to the fastened buttons, the black tube top filling the V. Hem still at y=51.5%.
- Hands: both at the lowest button at hip height (y=50.5%); her right hand (camera-left) pinches the button, her left hand (camera-right) pushes the buttonhole edge over it; elbows bent close to the waist; head tilted down toward her hands.
- Unchanged: the same belt (y=46.5%), ivory croc mini skirt (hem y=63.5%), sheer mocha tights, black knee-high boots, pearl studs, loose hair.

PHYSICS: the cardigan length is fixed at 52cm; above the fastened buttons the fronts fall open under gravity; the knit stretches slightly where the button is pulled; fingers grip the button; the skirt is stiff and unchanged; boots flat on the rug.

AVOID: text, divider line, any change to the left woman, white top on the right woman, straps, cardigan fully buttoned, cardigan worn backwards, wide bare stomach, necklace, extra fingers, warped hands, face change.
```

### KF3 — 목 뒤로 넘기기 (2,751자)
```
Photoreal vertical 9:16 split-screen fashion still, 2k. @image1 = the previous frame: keep its room, camera, framing, light, scale and the ENTIRE LEFT PANEL exactly; change only the RIGHT woman as written. @image2 = identity reference: use the woman from @image2 for face and body only; ignore her outfit, jewellery, background and any text. Two equal panels, no divider line. y = % of frame height from the top, x = % of frame width.

ROOM (unchanged): seamless pale cool-grey matte wall (#D3CED0), wall-floor line at y=80%, low shaggy rug with horizontal black (#141214) and off-white (#E4E0E0) streaks, soft even frontal daylight 5200K.

LEFT PANEL - WEARING (unchanged, frozen): centred at x=25%, head top y=13%, boot soles y=92%, standing square to camera, arms relaxed at her sides. Off-white scoop-neck tank tucked in; oxblood-brown (#3A2027) cable-knit crew-neck cardigan, seven white buttons, fully UNBUTTONED, hem y=51.5%; dark-chocolate leather belt, gunmetal buckle, y=46.5%; ivory croc-embossed mini skirt, hem y=63.5%; sheer mocha tights; black knee-high boots; pearl studs.

RIGHT PANEL - STYLING: centred at x=75%, facing camera, eyes to camera. She lifts the cardigan's neckline up and back to button it behind her neck, halter style:
- Hands at ear height (y=23%), one each side of her head, 8cm out from the ears. Each hand pinches one top front corner of the ribbed neckband (her right hand the corner with the top button, her left hand the corner with the top buttonhole) and draws it up and back toward the nape. Elbows bent sharply, pointing forward-out, both arms inside the right panel (x=55-96%).
- Because the neckline is pulled up, the whole cardigan rides up 15cm: the two fastened buttons now sit at y=40.5% and y=43.5%, the hem at y=44.5%, leaving a 2cm sliver of bare skin above the belt; the whole belt and buckle show. The fronts stretch taut from her hands down to the fastened buttons in a deep V; four open white buttons run up the camera-left edge of the V. The black tube top (top edge y=33%) fills the V. Sleeves bunch a little at the elbows, cuffs stay at the wrists.
- Unchanged: black strapless tube top, dark-chocolate belt (y=46.5%), ivory croc mini skirt (hem y=63.5%), sheer mocha tights, black knee-high boots, pearl studs, hair behind her shoulders.

PHYSICS: the cardigan is one 52cm garment: lifting its neckline raises its hem by the same 15cm; the stretched fronts are taut, the sleeves soft; skirt and belt never move; boots flat on the rug.

AVOID: text, divider line, any change to the left woman, cardigan pulled over the head or taken off, hands hidden behind the head, buttons on her back, cardigan hem below the belt, arms crossing into the left panel, white top, extra fingers, face change.
```

### KF4 — 뒤돌아 스카프 끼우기 (2,774자)
```
Photoreal vertical 9:16 split-screen fashion still, 2k. @image1 = the previous frame: keep its room, camera, framing, light, scale and the ENTIRE LEFT PANEL exactly; change only the RIGHT woman as written. @image2 = identity reference: use the woman from @image2 for face and body only; ignore her outfit, jewellery, background and any text. Two equal panels, no divider line. y = % of frame height from the top, x = % of frame width.

ROOM (unchanged): seamless pale cool-grey matte wall (#D3CED0), wall-floor line at y=80%, low shaggy rug with horizontal black (#141214) and off-white (#E4E0E0) streaks, soft even frontal daylight 5200K.

LEFT PANEL - WEARING (unchanged, frozen): centred at x=25%, head top y=13%, boot soles y=92%, standing square to camera, arms relaxed at her sides. Off-white scoop-neck tank tucked in; oxblood-brown (#3A2027) cable-knit crew-neck cardigan, seven white buttons, fully UNBUTTONED, hem y=51.5%; dark-chocolate leather belt, gunmetal buckle, y=46.5%; ivory croc-embossed mini skirt, hem y=63.5%; sheer mocha tights; black knee-high boots; pearl studs.

RIGHT PANEL - STYLING: now with her BACK to the camera, centred at x=75%, same scale and floor line, head facing the wall, all hair swept forward over her shoulders so the whole back is clear.
- Halter: the cardigan's top front corners are buttoned together behind her neck with one white button at the nape (y=27%).
- Open back: the cardigan back drops into a deep teardrop keyhole from the nape (y=28%) down to a point at mid-back (y=39.5%), 14cm wide at its widest (y=33%), edged by the 2cm ribbed band; inside it bare upper back and, at the tip, the straight top edge of the black tube top.
- Scarf: she HOLDS a skinny white (#F4F3F6) silk-twill scarf with small black (#1E1E26) polka dots (7mm, 2.5cm apart), 8cm wide, 140cm long. Its middle is looped once around the knit gathered at the keyhole tip (y=39.5%); its two halves run down and out to her hands. Both hands at waist height (y=44%), 12cm either side of the spine, pulling the ends apart; elbows bent out, inside the right panel. The knit below the loop is cinched into soft gathers.
- Cardigan back hem at y=44.5%, just above the belt; the dark-chocolate belt (y=46.5%) runs across the back. Ivory croc mini skirt (hem y=63.5%), sheer mocha tights with a thin dark seam up the back of each leg, black knee-high boots.

PHYSICS: the silk is light and drapes softly; the scarf is pulled taut between the loop and her hands; the knit gathers toward the loop; skirt and belt never move; boots flat on the rug.

AVOID: text, divider line, any change to the left woman, scarf at the front or around her neck, bow already tied, keyhole on the front, buttons down the back, hair covering the back, face visible, extra fingers.
```

### KF5 — 리본 완성 (2,758자)
```
Photoreal vertical 9:16 split-screen fashion still, 2k. @image1 = the previous frame: keep its room, camera, framing, light, scale and the ENTIRE LEFT PANEL exactly; change only the RIGHT woman as written. @image2 = identity reference: use the woman from @image2 for face and body only; ignore her outfit, jewellery, background and any text. Two equal panels, no divider line. y = % of frame height from the top, x = % of frame width.

ROOM (unchanged): seamless pale cool-grey matte wall (#D3CED0), wall-floor line at y=80%, low shaggy rug with horizontal black (#141214) and off-white (#E4E0E0) streaks, soft even frontal daylight 5200K.

LEFT PANEL - WEARING (unchanged, frozen): centred at x=25%, head top y=13%, boot soles y=92%, standing square to camera, arms relaxed at her sides. Off-white scoop-neck tank tucked in; oxblood-brown (#3A2027) cable-knit crew-neck cardigan, seven white buttons, fully UNBUTTONED, hem y=51.5%; dark-chocolate leather belt, gunmetal buckle, y=46.5%; ivory croc-embossed mini skirt, hem y=63.5%; sheer mocha tights; black knee-high boots; pearl studs.

RIGHT PANEL - STYLING: her BACK to the camera, centred at x=75%, same scale and floor line, head facing the wall, all hair swept forward over her shoulders so the whole back is clear. Arms relaxed at her sides, hands beside the thighs.
- Halter: the cardigan's top front corners are buttoned together behind her neck with one white button at the nape (y=27%).
- Open back: the cardigan back drops into a deep teardrop keyhole from the nape (y=28%) down to a point at mid-back (y=39.5%), 14cm wide at its widest (y=33%), edged by the 2cm ribbed band; inside it bare upper back and, at the tip, the straight top edge of the black tube top.
- Bow: a skinny white (#F4F3F6) silk-twill scarf with small black (#1E1E26) polka dots (7mm, 2.5cm apart), 8cm wide, is looped around the knit gathered at the keyhole tip (y=39.5%), and a 3cm vertical scarf band runs down to a neat bow at the centre back (knot y=41.5%): two 9cm loops spread sideways, two tails hang straight down over the skirt to y=54%. The knit around the loop is cinched into soft gathers.
- Cardigan back hem at y=44.5%, just above the belt; the dark-chocolate belt (y=46.5%) runs across the back. Ivory croc mini skirt (hem y=63.5%), sheer mocha tights with a thin dark seam up the back of each leg, black knee-high boots.

PHYSICS: the bow loops hold a soft rounded shape; the tails hang vertically under gravity and lie flat on the skirt; skirt and belt never move; boots flat on the rug.

AVOID: text, divider line, any change to the left woman, bow tied on the belt or at the front, scarf around her neck, keyhole on the front, buttons down the back, hair covering the back, face visible, extra fingers.
```

### KF6 — 최종 포즈 (2,806자)
```
Photoreal vertical 9:16 split-screen fashion still, 2k. @image1 = the previous frame: keep its room, camera, framing, light, scale and the ENTIRE LEFT PANEL exactly; change only the RIGHT woman as written. @image2 = identity reference: use the woman from @image2 for face and body only; ignore her outfit, jewellery, background and any text. Two equal panels, no divider line. y = % of frame height from the top, x = % of frame width.

ROOM (unchanged): seamless pale cool-grey matte wall (#D3CED0), wall-floor line at y=80%, low shaggy rug with horizontal black (#141214) and off-white (#E4E0E0) streaks, soft even frontal daylight 5200K.

LEFT PANEL - WEARING (unchanged, frozen): centred at x=25%, head top y=13%, boot soles y=92%, standing square to camera, arms relaxed at her sides. Off-white scoop-neck tank tucked in; oxblood-brown (#3A2027) cable-knit crew-neck cardigan, seven white buttons, fully UNBUTTONED, hem y=51.5%; dark-chocolate leather belt, gunmetal buckle, y=46.5%; ivory croc-embossed mini skirt, hem y=63.5%; sheer mocha tights; black knee-high boots; pearl studs.

RIGHT PANEL - STYLING, final look: centred at x=75%, same scale and floor line. Her body turns toward the right edge of the frame and on past profile, so her BACK and right side face the camera; her head turns over her right shoulder to look into the lens, chin slightly down. Hair swept forward over her left shoulder.
- New accessories: black (#121012) glossy acetate cat-eye sunglasses pushed up on top of her head like a headband (y=13.5%); thin silver hoop earrings, 5cm, instead of the pearl studs. Her right arm hangs straight at her side; the right hand (y=57%) HOLDS the thin 1cm strap of a black (#1A1517) croc-embossed leather half-moon shoulder bag, 30x17cm, hanging beside her right knee (y=69-82%).
- Seen on her back: one white button at the nape (y=27%); the teardrop keyhole from y=28% to its tip at y=39.5%, bare skin inside; a white (#F4F3F6) silk scarf with small black polka dots looped at the keyhole tip and tied in a bow at the centre back (knot y=41.5%), tails hanging to y=54%.
- Outfit unchanged: oxblood (#3A2027) cable-knit cardigan worn halter-style and cropped, hem at y=44.5%, a 2cm sliver of skin above the belt; lowest two buttons fastened at the front; black strapless tube top; dark-chocolate belt (y=46.5%); ivory croc mini skirt (hem y=63.5%); sheer mocha tights; black knee-high boots.

PHYSICS: the bag's weight pulls its strap straight down; the scarf tails hang vertically; skirt and belt never move; both boots on the rug, weight on her left leg.

AVOID: text, divider line, any change to the left woman, sunglasses over the eyes, bag worn crossbody, bag on the floor, bow at the front, keyhole on the front, hair covering the back, pearl studs, extra fingers, face change.
```
