# 가디건 기본착장 vs LOOK 3 — WEARING vs STYLING 키프레임 프롬프트

원본: "3 ways to wear cardigan" (720×1280, 30fps, 16.5초). 4fps 컨택트 시트: `ref_contact_4fps.jpg`

## 1. 원본 분석 (측정값)

| 구간 | 시간 | 내용 | 편집 |
|---|---|---|---|
| 기본착장 | 0.1–0.7s | 흰 탱크 + 단추 다 푼 가디건 + 벨트 + 미니스커트 + 부츠 | 0.1s 컷 |
| LOOK 3-① | 8.83–10.0s | (튜브탑으로 바뀐 상태) 맨 아래 단추 2개 잠그기 | 8.83s 점프컷 |
| LOOK 3-② | 10.0–11.2s | 맨 위 양쪽 모서리를 목 뒤로 넘겨 첫 단추를 뒷목에 잠그기(홀터) | 연속 |
| LOOK 3-③ | 11.2–12.93s | 등 클로즈업: 키홀 아래에 땡땡이 스카프 끼워 리본 묶기 | 11.2s 컷, 내부 점프컷 2개 |
| LOOK 3-④ | 12.93–16.0s | 선글라스(머리 위)·은색 후프·가방, 돌아서 뒤태 보여주기 | 12.93s 점프컷 |

가디건 구조(원본 측정): 케이블 니트 크루넥, 길이 52cm, 흰색 4구멍 단추 **7개**. LOOK 3에서 단추 2개를 잠근 뒤 목선을 들어 올리면 가디건 전체가 약 16cm 올라가 크롭 기장이 되고, 등에 폭 14cm 물방울 키홀이 생김.

## 2. 이번 컬러·배경 (원본에서 변경)

지난 릴스들이 브라운·아이보리 톤이라 겹치지 않게 바꿨습니다. 시안: `palette_board.png` (3번 + 배경 A 선택)

| 항목 | 원본 | 이번 |
|---|---|---|
| 가디건 | 옥스블러드 브라운 케이블 니트 | **베이비핑크 #E8BDC7, 얇은 민무늬 하이게이지 니트**(케이블 없음, 슬림핏, 엉덩이 길이 52cm), 흰 단추 7개 |
| 기본 이너 | 흰 탱크 | 퓨어 화이트 탱크 #F7F7F5 |
| LOOK 3 이너 | 블랙 튜브탑 | **화이트 튜브탑 #F6F5F3** |
| 스커트 | 아이보리 크로커 미니 | **라이트그레이 새틴 바이어스 롱스커트 #BFC1C6** (배꼽~바닥 위 6cm, 94cm) |
| 벨트 | 다크 초콜릿 | 블랙 2.5cm, 실버 버클 |
| 신발 | 블랙 니하이 부츠 | **실버 발레 플랫 #C9CBCF** (앞코만 보임) |
| 가방 | 블랙 반달백 | **화이트 반달 미니백 #F3F3F1** 24×13cm |
| 스카프·선글라스·후프 | 흰 바탕 검정 도트 / 블랙 / 실버 | 그대로 |
| 배경 | 회색 벽 + 흑백 줄무늬 러그 | **화이트 벽 #EDEDEB + 라이트그레이 마이크로시멘트 바닥 #C9C9C7** |

분할 화면 기준 위치 (y = 위에서부터 %): 머리 끝 13% · 벨트 45.5% · 스커트 밑단 89% · 발바닥 92% · 벽-바닥 경계 80%

- 1차 KF1(체리 레드)에서 가디건이 두꺼운 청키 니트에 허리 길이로 나와서, 얇은 민무늬 니트 + 엉덩이 길이로 고쳤고 AVOID에 chunky·cable knit, cropped cardigan을 넣었습니다.
- 원본 기본착장의 진주 목걸이는 규칙대로 뺐습니다.

## 3. 키프레임 (6장)

| # | 오른쪽(STYLING) 상태 | 원본 기준 |
|---|---|---|
| KF1 | 양쪽 동일 기본착장 | 0.4s |
| KF2 | 스냅: 화이트 튜브탑, 아래 단추 2개 잠그는 중 | 9.3s |
| KF3 | 맨 위 양쪽 모서리를 귀 높이로 들어 목 뒤로 넘기는 중 | 10.9s |
| KF4 | 뒤돌아 섬, 키홀 끝에 스카프 끼우고 양 끝 당기는 중 | 12.1s |
| KF5 | 리본 완성, 팔 내림 | 12.7s |
| KF6 | 스냅: 선글라스·후프·화이트 미니백, 어깨 너머로 돌아봄 | 13.6s |

**넣는 이미지**
- KF1: `@image1` = 모델 레퍼런스 (한 사람만, 글자 없이 자른 것)
- KF2–KF6: `@image1` = 직전 키프레임 결과, `@image2` = 모델 레퍼런스
- 결과마다 왼쪽 모델이 바뀌지 않았는지 확인 → 바뀌었으면 KF1의 왼쪽 절반을 합성해서 고침 (크레딧 0)

**영상 클립 계획 (키프레임 확정 후 프롬프트 작성)**

| 클립 | 이미지 | 내용 | 길이(안) |
|---|---|---|---|
| A | KF1 → KF2 → KF3 | 스냅으로 튜브탑 → 단추 2개 잠금 → 목 뒤로 넘김 | 4초 |
| B | KF3 → KF4 → KF5 → KF6 | 뒤돌기 → 스냅(스카프) → 리본 → 스냅(액세서리) → 돌아보기 | 6초 |

## 4. 키프레임 프롬프트 (Seedream 5.5, 9:16, 2k)

### KF1 — 0.0s 기본착장 (마스터) (2,662자)
```
Photoreal vertical 9:16 split-screen fashion still, 2k. Locked tripod at hip height, level and frontal, deep focus, full bodies from head to toe, nothing cropped. Two equal side-by-side panels, no divider line: the same woman twice, same room, same light. @image1 = identity reference: use the woman from @image1 for face and body only; ignore her outfit, jewellery, background and any text. Hair loose as in @image1. y = % of frame height from the top, x = % of frame width.

ROOM: seamless clean white matte wall (#EDEDEB); no baseboard, outlets, art or furniture. The wall meets the floor in one straight horizontal line at y=80%. Floor: smooth seamless light-grey (#C9C9C7) matte microcement with a faint cloudy texture. Soft even frontal daylight, 5500K, low contrast, only soft contact shadows under the feet. Top 10% of the frame is plain wall.

OUTFIT (both women, identical), inner to outer, top to bottom: pure white (#F7F7F5) fine-rib cotton scoop-neck tank, tucked in. Over it a baby-pink (#E8BDC7) THIN lightweight crew-neck cardigan: plain smooth 16-gauge fine knit, no cables, no texture, 2mm thin, soft matte surface, slim fitted body, slim sleeves close to the arm ending at the wrist bone, 1.5cm fine ribbed neckband, cuffs and hem, seven 1.3cm white (#F2EEF0) four-hole buttons down the centre front; 52cm long, hip length: hem at the upper hip 12cm below the belt (y=51.5%); worn fully UNBUTTONED, fronts hanging straight down 10cm apart. A 2.5cm black (#111013) leather belt, small square silver buckle, at the navel (y=45.5%). Light-grey (#BFC1C6) heavy satin bias-cut maxi skirt, 94cm long, from the navel to 6cm above the floor (hem y=89%), fluid, cool silvery sheen. Silver (#C9CBCF) metallic leather ballet flats, only the toes peek out below the hem. Tiny pearl stud earrings.

LEFT PANEL - WEARING: centred at x=25%, head top y=13%, soles y=92%. She stands square to camera, weight even, arms relaxed at her sides, hands beside the thighs, calm face, eyes to camera.
RIGHT PANEL - STYLING: centred at x=75%, same scale and floor line, the same pose and the same outfit as the left woman.

PHYSICS: the open cardigan fronts hang vertically under gravity; the thin knit lies close to the body and drapes softly; the satin skirt hangs straight in soft vertical folds and keeps its length; all four feet flat on the floor.

AVOID: text, logos, watermark, divider line, chunky, thick or cable knit, bulky sleeves, cropped cardigan, buttoned cardigan, cream or ivory top, brown clothing, rug, mini skirt, skirt slit, necklace, bracelet, extra people, the two women looking different, warped hands, extra fingers, cropped feet, plastic skin.
```

### KF2 — 화이트 튜브탑 + 아래 단추 2개 (2,558자)
```
Photoreal vertical 9:16 split-screen fashion still, 2k. @image1 = the previous frame: keep its room, camera, framing, light, scale and the ENTIRE LEFT PANEL exactly; change only the RIGHT woman as written. @image2 = identity reference: use the woman from @image2 for face and body only; ignore her outfit, jewellery, background and any text. Two equal panels, no divider line. y = % of frame height from the top, x = % of frame width.

ROOM (unchanged): seamless clean white matte wall (#EDEDEB), wall-floor line at y=80%, smooth light-grey (#C9C9C7) matte microcement floor, soft even frontal daylight 5500K.

LEFT PANEL - WEARING (unchanged, frozen): centred at x=25%, head top y=13%, soles y=92%, standing square to camera, arms relaxed at her sides. Pure white scoop-neck tank tucked in; baby-pink (#E8BDC7) thin smooth fine-knit crew-neck cardigan, seven white buttons, fully UNBUTTONED, hem y=51.5%; slim black leather belt, silver buckle, y=45.5%; light-grey satin maxi skirt, hem y=89%; silver ballet flats; pearl studs.

RIGHT PANEL - STYLING: centred at x=75%, same scale and floor line, facing camera. Inner to outer:
- The scoop-neck tank is GONE. She now wears a white (#F6F5F3) matte stretch-jersey strapless tube top: straight top edge across the upper bust (y=33%), lower edge 3cm above the belt (y=43.5%), a 3cm strip of bare skin between it and the belt, skin-tight, no straps.
- The same baby-pink cardigan, now with only the LOWEST TWO buttons fastened (y=47.5% and y=50.5%); the five buttons above stay open, so the fronts part into an inverted V from the neckband down to the fastened buttons, the white tube top filling the V. Hem still at y=51.5%.
- Hands: both at the lowest button at hip height (y=50.5%); her right hand (camera-left) pinches the button, her left hand (camera-right) pushes the buttonhole edge over it; elbows bent close to the waist; head tilted down toward her hands.
- Unchanged: black belt (y=45.5%), light-grey satin maxi skirt (hem y=89%), silver ballet flats, pearl studs, loose hair.

PHYSICS: the cardigan length is fixed at 52cm; above the fastened buttons the fronts fall open under gravity; the knit stretches slightly where the button is pulled; fingers grip the button; the satin skirt hangs straight and unchanged; feet flat on the floor.

AVOID: text, divider line, any change to the left woman, chunky or cable knit, scoop neckline or straps on the right woman, cardigan fully buttoned, cardigan worn backwards, wide bare stomach, brown clothing, necklace, extra fingers, warped hands, face change.
```

### KF3 — 목 뒤로 넘기기 (2,936자)
이미지: `@image1` = KF2 결과, `@image2` = 모델 레퍼런스, `@image3` = `kf3_pose_ref.png` (원본 10.9초, 얼굴 흐림·글자 제거)
```
Photoreal vertical 9:16 split-screen fashion still, 2k. @image1 = the previous frame: keep its room, camera, framing, light, scale and the ENTIRE LEFT PANEL exactly; change only the RIGHT woman as written. @image2 = identity reference: use the woman from @image2 for face and body only; ignore her outfit, jewellery, background and any text. @image3 = POSE REFERENCE for the right woman only: copy exactly how the cardigan is held and shaped in @image3 (hands, wide-open neckline, deep V, raised hem above the belt); ignore its colours, skirt, room and person. Two equal panels, no divider line. y = % of frame height from the top, x = % of frame width.

ROOM (unchanged): seamless clean white matte wall (#EDEDEB), wall-floor line at y=80%, smooth light-grey (#C9C9C7) matte microcement floor, soft even frontal daylight 5500K.

LEFT PANEL - WEARING (unchanged, frozen): centred at x=25%, head top y=13%, soles y=92%, standing square to camera, arms relaxed at her sides. Pure white scoop-neck tank tucked in; baby-pink (#E8BDC7) thin smooth fine-knit crew-neck cardigan, seven white buttons, fully UNBUTTONED, hem y=51.5%; slim black leather belt, silver buckle, y=45.5%; light-grey satin maxi skirt, hem y=89%; silver ballet flats; pearl studs.

RIGHT PANEL - STYLING: centred at x=75%, facing camera, eyes to camera, exactly the pose of @image3:
- Both hands raised to ear height (y=22%), each 10cm out from the ear, pinching the cardigan's two top front corners (right hand: the corner with the top button; left hand: the corner with its buttonhole). These corners are part of the cardigan's front edges, not a separate strip.
- The neckline is stretched wide open: the cardigan's shoulders slide down onto her upper arms, baring her neck, collarbones and the tops of her shoulders. From each hand the front edge falls in a straight taut line down across the chest to the two fastened buttons (y=40% and y=43%), making one deep V; four open white buttons run down the camera-left edge of the V.
- The lift has raised the whole cardigan 16cm: hem at y=44%, ABOVE the belt; the whole belt and buckle show, with a 2cm sliver of skin above the belt. Sleeves still cover the arms to the wrists; elbows out at shoulder height, inside the right panel (x=54-96%).
- Inside the V: strapless white (#F6F5F3) tube top, straight top edge across the upper bust (y=33%); no straps, no necklace.
- Unchanged: black belt (y=45.5%), light-grey satin maxi skirt (hem y=89%), silver ballet flats, pearl studs, hair behind her shoulders.

PHYSICS: the cardigan is one 52cm garment: lifting its corners raises its hem by the same 16cm; the front edges are taut, the rest soft; skirt and belt never move; feet flat on the floor.

AVOID: text, divider line, any change to the left woman, separate fabric strip or scarf in her hands, hood, crew neckline still closed, cardigan hem covering the belt, tank top, straps, necklace, extra fingers, face change.
```

### KF4 — 뒤돌아 스카프 끼우기 (2,833자)
이미지: `@image1` = 직전 키프레임 결과, `@image2` = 모델 레퍼런스, `@image3` = `kf4_pose_ref.png` (원본 12.1초 등 클로즈업, 글자 잘라냄)
```
Photoreal vertical 9:16 split-screen fashion still, 2k. @image1 = the previous frame: keep its room, camera, framing, light, scale and the ENTIRE LEFT PANEL exactly; change only the RIGHT woman as written. @image2 = identity reference: use the woman from @image2 for face and body only; ignore her outfit, jewellery, background and any text. @image3 = POSE REFERENCE for the right woman only: copy the open back, keyhole, scarf loop and hand positions from @image3; ignore its colours, skirt, accessories, room and person. Two equal panels, no divider line. y = % of frame height from the top, x = % of frame width.

ROOM (unchanged): seamless clean white matte wall (#EDEDEB), wall-floor line at y=80%, smooth light-grey (#C9C9C7) matte microcement floor, soft even frontal daylight 5500K.

LEFT PANEL - WEARING (unchanged, frozen): centred at x=25%, head top y=13%, soles y=92%, standing square to camera, arms relaxed at her sides. Pure white scoop-neck tank tucked in; baby-pink (#E8BDC7) thin smooth fine-knit crew-neck cardigan, seven white buttons, fully UNBUTTONED, hem y=51.5%; slim black leather belt, silver buckle, y=45.5%; light-grey satin maxi skirt, hem y=89%; silver ballet flats; pearl studs.

RIGHT PANEL - STYLING: her BACK to the camera, centred at x=75%, same scale and floor line, head facing the wall, hair swept forward over her left shoulder so the whole back is clear.
- Cardigan worn the normal way: its seven buttons stay on her FRONT. Only the top front corners now wrap behind her neck and fasten with ONE white button at the nape (y=27%); no other buttons on her back.
- Open back as in @image3: a deep teardrop keyhole from the nape (y=28%) down to a point at mid-back (y=39.5%), 14cm wide at its widest (y=33%), edged by the fine ribbed band; inside it bare upper back and, at the tip, the straight top edge of the white tube top.
- Scarf, as in @image3: a skinny white (#F4F3F6) silk-twill scarf with small black (#1E1E26) polka dots (7mm, 2.5cm apart), 8cm wide. Its middle is looped once around the knit gathered at the keyhole tip (y=39.5%); both halves come down from it. Her hands are at the small of her back (y=43%), 8cm either side of the spine, each holding one half below the loop, starting the knot; the long ends hang straight down to y=60%. Elbows inside the right panel.
- Cardigan back hem at y=44%, just above the belt; black belt (y=45.5%) across the back; light-grey satin maxi skirt falling straight to y=89%; silver ballet flats.

PHYSICS: light silk ends hang vertically; the knit gathers toward the loop; skirt and belt never move.

AVOID: text, divider line, any change to the left woman, cardigan worn backwards, row of buttons down the back, small round keyhole, scarf stretched sideways, scarf around her neck, bow finished, hair over the back, face visible, extra fingers.
```

### KF5 — 리본 완성 (2,883자)
이미지: `@image1` = 직전 키프레임 결과, `@image2` = 모델 레퍼런스, `@image3` = `kf5_pose_ref.png` (원본 14.9초 뒷모습, 글자 잘라냄)
```
Photoreal vertical 9:16 split-screen fashion still, 2k. @image1 = the previous frame: keep its room, camera, framing, light, scale and the ENTIRE LEFT PANEL exactly; change only the RIGHT woman as written. @image2 = identity reference: use the woman from @image2 for face and body only; ignore her outfit, jewellery, background and any text. @image3 = POSE REFERENCE for the right woman only: copy the open back, keyhole and the finished scarf bow from @image3; ignore its colours, skirt, accessories, room and person. Two equal panels, no divider line. y = % of frame height from the top, x = % of frame width.

ROOM (unchanged): seamless clean white matte wall (#EDEDEB), wall-floor line at y=80%, smooth light-grey (#C9C9C7) matte microcement floor, soft even frontal daylight 5500K.

LEFT PANEL - WEARING (unchanged, frozen): centred at x=25%, head top y=13%, soles y=92%, standing square to camera, arms relaxed at her sides. Pure white scoop-neck tank tucked in; baby-pink (#E8BDC7) thin smooth fine-knit crew-neck cardigan, seven white buttons, fully UNBUTTONED, hem y=51.5%; slim black leather belt, silver buckle, y=45.5%; light-grey satin maxi skirt, hem y=89%; silver ballet flats; pearl studs.

RIGHT PANEL - STYLING: her BACK to the camera, centred at x=75%, same scale and floor line, head facing the wall, hair swept forward over her left shoulder so the whole back is clear. Arms relaxed at her sides.
- Cardigan worn the normal way: its seven buttons stay on her FRONT. Only the top front corners now wrap behind her neck and fasten with ONE white button at the nape (y=27%); no other buttons on her back.
- Open back as in @image3: a deep teardrop keyhole from the nape (y=28%) down to a point at mid-back (y=39.5%), 14cm wide at its widest (y=33%), edged by the fine ribbed band; inside it bare upper back and, at the tip, the straight top edge of the white tube top.
- Bow, as in @image3: a skinny white (#F4F3F6) silk-twill scarf with small black (#1E1E26) polka dots (7mm, 2.5cm apart), 8cm wide, is looped around the knit gathered at the keyhole tip (y=39.5%); a 3cm vertical scarf band runs down to a neat bow at the centre back (knot y=41.5%): two small 8cm loops, two tails hanging straight down over the skirt to y=56%. The knit around the loop is cinched into soft gathers.
- Cardigan back hem at y=44%, just above the belt; black belt (y=45.5%) across the back; light-grey satin maxi skirt falling straight to y=89%; silver ballet flats.

PHYSICS: the bow loops hold a soft rounded shape; the tails hang vertically and lie on the satin; skirt and belt never move; feet flat on the floor.

AVOID: text, divider line, any change to the left woman, cardigan worn backwards, row of buttons down the back, small round keyhole, bow on the belt or at the front, scarf around her neck, hair covering the back, sunglasses, hoops, bag, face visible, extra fingers.
```

### KF6 — 최종 포즈 (2,829자)
이미지: `@image1` = 직전 키프레임 결과, `@image2` = 모델 레퍼런스, `@image3` = `kf6_pose_ref.png` (원본 13.6초, 얼굴 흐림·글자 잘라냄)
```
Photoreal vertical 9:16 split-screen fashion still, 2k. @image1 = the previous frame: keep its room, camera, framing, light, scale and the ENTIRE LEFT PANEL exactly; change only the RIGHT woman as written. @image2 = identity reference: use the woman from @image2 for face and body only; ignore her outfit, jewellery, background and any text. @image3 = POSE REFERENCE for the right woman only: copy the body turn, over-the-shoulder look, visible open back and bow, and the bag hold from @image3; ignore its colours, skirt, accessories, room and person. Two equal panels, no divider line. y = % of frame height from the top, x = % of frame width.

ROOM (unchanged): seamless clean white matte wall (#EDEDEB), wall-floor line at y=80%, smooth light-grey (#C9C9C7) matte microcement floor, soft even frontal daylight 5500K.

LEFT PANEL - WEARING (unchanged, frozen): centred at x=25%, head top y=13%, soles y=92%, standing square to camera, arms relaxed at her sides. Pure white scoop-neck tank tucked in; baby-pink (#E8BDC7) thin smooth fine-knit crew-neck cardigan, seven white buttons, fully UNBUTTONED, hem y=51.5%; slim black leather belt, silver buckle, y=45.5%; light-grey satin maxi skirt, hem y=89%; silver ballet flats; pearl studs.

RIGHT PANEL - STYLING, final look, pose as in @image3: centred at x=75%, same scale and floor line. Her body turns toward the right edge of the frame and on past profile, so her BACK and right side face the camera; her head turns over her right shoulder to look into the lens, chin slightly down. Hair swept forward over her left shoulder.
- New: black (#121012) glossy cat-eye sunglasses pushed up on top of her head (y=13.5%); thin silver 5cm hoop earrings instead of the pearl studs. Her right arm hangs straight; the right hand (y=55%) HOLDS the thin strap of a white (#F3F3F1) smooth leather half-moon mini bag, 24x13cm, hanging beside her right thigh (y=63-70%).
- On her back: one white button at the nape (y=27%); the teardrop keyhole from y=28% to its tip at y=39.5%, bare skin inside; the white polka-dot scarf looped at the keyhole tip and tied in a bow at the centre back (knot y=41.5%), tails to y=56%. Front buttons stay on her front.
- Unchanged: baby-pink (#E8BDC7) thin fine-knit cardigan worn halter-style and cropped, hem at y=44%; white strapless tube top; black belt (y=45.5%), light-grey satin maxi skirt (hem y=89%), silver ballet flats.

PHYSICS: the bag's weight pulls its strap straight down; the scarf tails hang vertically; the satin skirt swings slightly from the turn but keeps its length; weight on her left leg.

AVOID: text, divider line, any change to the left woman, cardigan worn backwards, buttons down the back, sunglasses over the eyes, bag worn crossbody, black bag, bow at the front, hair covering the back, pearl studs, extra fingers, face change.
```


## 5. 수정 방식: 뒷모습은 오른쪽 모델만 따로 생성 → 합성

분할 화면 프롬프트(@image1 = 직전 키프레임)로는 AI가 직전 이미지를 그대로 따라가서, @image3 레퍼런스를 넣어도 뒤태 구조(뒷목 단추, 물방울 키홀, 스카프 고리)가 안 나옴.
→ **원본 사진 자체를 편집 바탕(@image1)으로 넣고 색·스커트·배경만 바꾼 1인 이미지**를 만든 뒤, 왼쪽 절반(KF1)과 합성.

- KF4(스카프 매는 중)는 빼고, 영상에서 뒤돌기 → 스냅 컷으로 리본 완성(KF5)으로 넘어감 (원본도 이 구간이 점프컷).
- KF5 단독: `@image1` = `kf5_base.png` (원본 14.9초, 글자 지우고 9:16로 확장), `@image2` = 모델 레퍼런스

### KF5 단독 (1인, 편집) (2,117자)
이미지: `@image1` = `kf5_base.png`, `@image2` = `identity_left_model.png` (합성할 왼쪽 모델을 잘라낸 것)
```
Edit @image1, a full-body back view of a woman, into a photoreal vertical 9:16 fashion still, 2k. @image2 = identity reference (the same woman as the left panel of the reel): match her hair colour, hair texture, skin tone and body exactly; ignore her outfit, jewellery, background and any text.

KEEP EXACTLY FROM @image1: her pose, position, scale and camera angle; the cardigan's shape: one button at the nape, the deep teardrop open-back keyhole from the nape to mid-back, the knit gathered at the keyhole tip, the polka-dot scarf looped there and tied in a small bow with two tails hanging straight down; the cropped cardigan hem just above the belt; the belt across the back.

CHANGE:
- Cardigan colour and weight: baby pink (#E8BDC7), thin smooth fine knit, 2mm, no cables, no texture, same shape and fit.
- Inside the keyhole: bare upper back; at the tip, the straight top edge of a white (#F6F5F3) strapless tube top.
- Belt: slim black leather.
- Skirt: replace the mini skirt with a light-grey (#BFC1C6) satin bias-cut maxi skirt from the waist to 6cm above the floor, fluid, cool silvery sheen, hanging straight.
- Complete the full body down to the floor: silver (#C9CBCF) metallic ballet flats, toes hidden under the hem at the back; no boots, no tights.
- Hair: long dark-brown hair with soft loose waves and a centre part, exactly like the woman in @image2; swept forward over her left shoulder so the whole back is clear. Tiny pearl stud earrings only.
- Remove the hoop earrings, sunglasses and bag. Arms relaxed at her sides, both hands empty.
- Background: seamless clean white matte wall (#EDEDEB); smooth light-grey (#C9C9C7) microcement floor; one straight wall-floor line at y=80%; no outlets, no rug. Extend the scene so it fills the whole frame naturally: head top at y=13%, soles at y=92%, figure centred.
- Soft even frontal daylight, 5500K, soft contact shadows under the feet.

AVOID: text, frame or border, rug, outlets, bag, boots, mini skirt, cable or chunky knit, brown clothing, cardigan worn backwards, row of buttons down the back, scarf around the neck, face visible, extra fingers.
```

합성: `keyframes/KF5_composite.png` (왼쪽 = KF3 2차 결과의 왼쪽 절반, 오른쪽 = KF5 단독 결과를 크기·위치·벽 톤 맞춰 합성)


### KF5.5 단독 — 옆모습 (1인, 편집) (2,425자)
KF5(뒷모습) → KF5.5(옆모습, 스냅으로 선글라스·후프·가방 등장) → KF6(정면). 이미지: `@image1` = `kf55_base.png` (원본 13.6초, 얼굴 흐림·글자 제거, 9:16 확장), `@image2` = `identity_left_model.png`
```
Edit @image1, a full-body side view of a woman, into a photoreal vertical 9:16 fashion still, 2k. @image2 = identity reference (the same woman as the left panel of the reel): use her face, hair colour, hair texture, skin tone and body exactly; ignore her outfit, jewellery, background and any text.

KEEP EXACTLY FROM @image1: her pose, position, scale and camera angle: body in profile facing the right edge of the frame, turned slightly further so part of her back shows, head turned over her right shoulder to look into the lens; the cardigan's halter shape: one button at the nape, the open-back keyhole visible on her back, the polka-dot scarf bow at the centre back with tails hanging down; cropped cardigan hem just above the belt; her right arm hanging straight, the hand holding the bag strap.

CHANGE:
- Face: the woman from @image2, chin slightly down, calm look into the lens.
- Cardigan colour and weight: baby pink (#E8BDC7), thin smooth fine knit, 2mm, no cables, no texture, same shape and fit.
- Tube top: white (#F6F5F3) strapless, its edge just visible at the side.
- Belt: slim black leather.
- Skirt: replace the mini skirt with a light-grey (#BFC1C6) satin bias-cut maxi skirt from the waist to 6cm above the floor, fluid, cool silvery sheen, hanging straight.
- Complete the full body down to the floor: silver (#C9CBCF) metallic ballet flats; no boots, no tights.
- Bag: replace with a white (#F3F3F1) smooth leather half-moon mini bag, 24x13cm; her right hand holds its thin strap, the bag hanging beside her right knee.
- Accessories: black glossy cat-eye sunglasses pushed up on top of her head; thin silver 5cm hoop earrings. No necklace.
- Hair: long dark-brown with soft loose waves and a centre part, as in @image2, swept forward over her left shoulder so the back and bow stay visible.
- Background: seamless clean white matte wall (#EDEDEB); smooth light-grey (#C9C9C7) microcement floor; one straight wall-floor line at y=80%; no outlets, no rug. Extend the scene to fill the whole frame naturally: head top at y=13%, soles at y=92%, figure centred.
- Soft even frontal daylight, 5500K, soft contact shadows under the feet.

AVOID: text, frame or border, blurred face, rug, outlets, black bag, bag on the floor, boots, mini skirt, cable or chunky knit, brown clothing, cardigan worn backwards, buttons down the back, hair covering the back, necklace, sunglasses over the eyes, extra fingers.
```

### KF6 단독 — 정면 최종 포즈 (1인, 편집) (2,498자)
이미지: `@image1` = `kf6_base.png` (원본 14.5초 정면), `@image2` = `identity_face.png` (**얼굴·머리만** — 몸까지 나온 사진을 넣으면 그 옷을 따라 입음)
단추 고정(원본 측정 → 바탕 사진 좌표): 앞에서 보이는 단추 6개 = 열림 4개(V 왼쪽 가장자리 26.5/29.5/32.5/36%) + 잠김 2개(가운데 39.5/42.5%), 맨 위 1개는 뒷목에 잠김
```
Edit @image1, a full-body front view of a woman, into a photoreal vertical 9:16 fashion still, 2k. @image2 = FACE AND HAIR ONLY: use her face, hair colour and hair texture; take nothing else from @image2. Outfit, pose and garment construction come ONLY from @image1. y = % of frame height from the top.

GARMENT LOCK - copy the cardigan from @image1 exactly, change only its colour:
- It is worn as a HALTER: its two front edges rise from the centre up to both sides of the neck and wrap behind the neck, where the top button is fastened (hidden at the nape). Shoulders and arms stay fully covered by the knit. Bare neck, no straps of any kind.
- Deep V front with its point at y=38%.
- Buttons visible from the front: exactly SIX. Four OPEN buttons on the camera-left edge of the V at y=26.5%, 29.5%, 32.5% and 36%. Two FASTENED buttons at the centre at y=39.5% and y=42.5%. No other buttons.
- Cropped hem at y=44.5%, slightly lifted at the centre; a thin sliver of bare skin between hem and belt.
- Inside the V: a white (#F6F5F3) strapless tube top, straight top edge at y=33.5%.
- Her right hand holds the bag strap at chest height on her left shoulder, as in @image1.

CHANGE:
- Cardigan: baby pink (#E8BDC7), thin smooth fine knit, 2mm, no cables; white (#F2EEF0) buttons.
- Belt at y=46.5%: slim black leather, small silver buckle.
- Skirt: replace the mini skirt with a light-grey (#BFC1C6) satin bias-cut maxi skirt from the belt to 6cm above the floor, fluid, silvery sheen.
- Complete the body to the floor: silver (#C9CBCF) metallic ballet flats, toes peeking out; no boots, no tights.
- Bag: white (#F3F3F1) smooth leather half-moon mini bag, 24x13cm, thin strap over her left shoulder, bag at her left hip.
- Black glossy cat-eye sunglasses pushed up on top of her head; thin silver 5cm hoops. No necklace.
- Hair: long dark-brown soft waves, centre part, falling behind her shoulders so the V stays visible.
- Background: seamless white matte wall (#EDEDEB), smooth light-grey (#C9C9C7) microcement floor, wall-floor line at y=80%, no outlets, no rug. Fill the whole frame: head top y=13%, soles y=92%, figure centred. Soft even frontal daylight 5500K.

AVOID: text, border, blurred face, normal open cardigan, crew neckline, halter strap or straps on the top, tank top, more or fewer than six visible buttons, buttons fastened above y=39%, cardigan covering the belt, rug, black bag, boots, mini skirt, cable knit, brown clothing, necklace, sunglasses over the eyes, extra fingers.
```


### KF6 편집 모드 (권장)
가디건 홀터 구조가 생성 모드에서는 계속 일반 가디건으로 바뀌어서, 원본 프레임의 가디건을 **직접 핑크로, 튜브탑을 흰색으로 칠한 바탕**(`kf6_base_pink.png`)을 만들고 앱의 **편집** 기능으로 나머지만 바꿈.
- 앱에서 `kf6_base_pink.png`를 열고 **편집** → `@image2` = `identity_face.png`
- 모델은 lite보다 상위 모델(Seedream 5.5 등)을 권장
```
Edit this photo. Keep the pink cardigan EXACTLY as it is: same halter shape wrapped behind the neck, same deep V, same six buttons in the same places (four open on the left edge of the V, two fastened at the centre), same cropped hem above the belt, same white strapless top inside the V. Do not redraw or reshape the cardigan.

Change only:
1. Face and hair: the woman in @image2 (face and hair only), soft smile, eyes to camera; black cat-eye sunglasses pushed up on her head; thin silver hoop earrings.
2. Belt: slim black leather with a small silver buckle.
3. Skirt: light-grey satin maxi skirt with a silvery sheen, from the belt to just above the floor.
4. Shoes: silver metallic ballet flats; no boots, no tights.
5. Bag: white smooth leather half-moon mini bag on the same thin strap.
6. Background: plain white wall and smooth light-grey concrete floor; remove the rug and wall outlets; fill the blurred edges naturally.
7. Clean the dark outline around the cardigan so the knit edge looks natural.

Photoreal, vertical 9:16, full body from head to toe, soft even daylight. No text.
```


### KF6 새로 생성 (최종 조합) (2,203자)
가장 근접했던 조합: `@image1` = `identity_face.png` (얼굴·머리만), `@image2` = `kf6_base.png` (**원본** 바탕, 핑크로 칠한 버전 아님). "halter" 단어 없이 정면에서 보이는 모습만 묘사.
```
Photoreal vertical 9:16 full-body fashion photo, 2k. One woman standing facing the camera, head to toe, centred: head top at 13% of the frame height, soles at 92%. @image1 = her face and hair only (long dark-brown soft waves, centre part); take nothing else from @image1. @image2 = pose and cardigan-shape reference: copy her pose, the bag hold and the cardigan's deep narrow V and cropped length from @image2; ignore its colours, face, skirt, shoes and background.

CARDIGAN (exactly as seen from the front): baby-pink (#E8BDC7) thin smooth flat fine-knit cardigan (no ribbing, no cables), long slim sleeves to the wrists, shoulders fully covered. Very deep, narrow V opening: its two edges start high at the sides of her neck and run straight down to meet low at the waist. ONLY the lowest two buttons are fastened, at the waist. Above them the V stays open, and four white buttons sit along the camera-left edge of the V. Six buttons visible in total. Cropped hem 2cm above the belt, a thin sliver of skin showing.

TOP: inside the V, a plain white strapless bandeau tube top with a straight top edge across the upper bust. Bare neck and collarbones. Nothing around the neck.

LOWER: slim black leather belt with a small silver buckle; light-grey (#BFC1C6) satin bias-cut maxi skirt from the belt to 6cm above the floor, fluid, silvery sheen; silver metallic ballet flats, toes peeking out.

ACCESSORIES: black glossy cat-eye sunglasses pushed up on top of her head; thin silver 5cm hoop earrings; no necklace. Her right hand holds the thin strap of a white smooth leather half-moon mini bag at chest height on her left shoulder; the bag hangs at her left hip.

SCENE: plain white matte wall, smooth light-grey concrete floor, wall-floor line at 80% of the frame height, no baseboard clutter, no rug. Soft even frontal daylight, soft shadows under the feet. Calm soft smile, eyes to camera.

AVOID: ribbed or cable knit, straps or a neck strap on the top, halter-neck top, tank top, cardigan buttoned higher than the waist, normal wide-open cardigan, cardigan covering the belt, crew neckline, chunky knit, brown, boots, mini skirt, black bag, necklace, sunglasses over the eyes, text, extra fingers.
```


### KF5.5 새로 생성 — 옆모습 v2 (2,373자)
v1 문제: 리본이 옆구리에, 트임이 네모 + 튜브탑이 넓게, 몸이 비틀림, 머리·발 잘림 → KF5 결과를 등 디테일 레퍼런스로 추가.
이미지: `@image1` = `identity_face.png`, `@image2` = `kf55_base.png`, `@image3` = `keyframes/KF5_single.png`
```
Photoreal vertical 9:16 full-body fashion photo, 2k. One woman, the whole body inside the frame: head top at 13% of the frame height, both feet visible on the floor at 92%, centred. @image1 = her face and hair only (long dark-brown soft waves, centre part). @image2 = body angle and bag-hold reference. @image3 = BACK-DETAIL reference: copy exactly the teardrop open back, the single nape button, and the scarf bow position and shape from @image3; ignore its hair and background. Take nothing else from the references.

POSE (natural, not twisted): she stands in a three-quarter back view, feet, hips and shoulders all turned the same way, toward the right edge of the frame, so her back and right side face the camera. Only her head turns over her right shoulder to look into the lens. Hair swept forward over her far shoulder so the whole back stays clear. Her right arm hangs straight at her side; the right hand holds the thin strap of a white smooth leather half-moon mini bag beside her right thigh.

BACK, exactly as in @image3: one white button at the nape; below it a teardrop-shaped open back from just under the nape to mid-back, bare skin inside, narrowing to a point at mid-back where only a thin straight edge of a white strapless tube top shows. At that point the knit is gathered toward the spine and a white silk scarf with small black polka dots is looped around it and tied in a small bow at the CENTRE of the back, just above the cardigan hem; two tails hang straight down over the skirt. The bow is on the spine line, never at the side.

CARDIGAN: baby-pink (#E8BDC7) soft fine knit with a subtle fine vertical rib, long slim sleeves to the wrists, cropped hem just above the belt; its buttons are on her front.

LOWER: slim black leather belt; light-grey (#BFC1C6) satin bias-cut maxi skirt to 6cm above the floor, silvery sheen; silver metallic ballet flats.

ACCESSORIES: black glossy cat-eye sunglasses pushed up on top of her head; thin silver 5cm hoops; no necklace.

SCENE: plain white matte wall, smooth light-grey concrete floor, wall-floor line at 80% of the frame height. Soft even frontal daylight.

AVOID: twisted torso, bow at the side or hip, square or rectangular back cutout, wide white top filling the open back, buttons down the back, hair covering the back, straps, chunky knit, black bag, head or feet cropped, text, extra fingers.
```

합성: `keyframes/KF6_composite.png` (왼쪽 = KF3 2차 결과의 왼쪽, 오른쪽 = `KF6_single_fixed.png`)


### KF4 다시 — 스카프 매는 중 (1인) (1,799자)
이미지: `@image1` = `keyframes/KF5_single.png` (전신 구도·옷 바탕), `@image2` = `identity_face.png` (머리만), `@image3` = `kf4_pose_ref.png` (원본 12.1초 손동작)
```
Photoreal vertical 9:16 full-body fashion photo, 2k. One woman seen from the back, the whole body inside the frame: head top at 13% of the frame height, both feet on the floor at 92%, centred.
@image1 = BASE: keep her outfit, framing, standing pose, the teardrop open back with the single nape button, the cropped cardigan, belt, skirt, shoes, wall and floor exactly as in @image1.
@image2 = HAIR ONLY: give her this long dark-brown hair with soft loose waves.
@image3 = HAND-ACTION reference: copy how the hands hold the scarf at the small of the back in @image3; ignore its colours, skirt and background.

CHANGE ONLY THIS FROM @image1 - the scarf is being tied, not finished:
- A white silk scarf with small black polka dots is looped once around the knit gathered at the tip of the open back, on the spine line.
- Both her arms are bent behind her back. Her hands are at the small of her back, 8cm either side of the spine, just above the cardigan hem; each hand pinches one half of the scarf just below the loop, starting the knot.
- The two long scarf ends hang straight down from her hands over the satin skirt to mid-thigh.
- No finished bow yet.

KEEP: baby-pink fine-knit cardigan, buttons on her front only, one white button at the nape, teardrop open back with bare skin and only a thin edge of the white strapless tube top at its tip; slim black belt; light-grey satin maxi skirt; silver ballet flats; plain white wall, light-grey floor; soft even daylight. Hair swept forward over her left shoulder so the whole back stays visible; face not visible.

AVOID: finished bow, scarf stretched sideways, scarf around the neck, buttons down the back, square cutout, wide white top in the open back, black straight hair, hair covering the back, hands hidden, extra fingers, twisted arms, text.
```


### KF4 v2 — 스카프를 허리 쪽으로 통과시키는 중 (원본 11.27초 그대로) (2,240자)
이미지: `@image1` = `keyframes/KF5_single.png`, `@image2` = `identity_face.png`, `@image3` = `kf4_pose_ref_v2.png` (원본 11.27초, 자막 잘라냄)
```
Photoreal vertical 9:16 full-body fashion photo, 2k. One woman seen from the back, the whole body inside the frame: head top at 13% of the frame height, both feet on the floor at 92%, centred.
@image1 = BASE: keep her outfit, framing, the teardrop open back with the single nape button, the cropped cardigan, belt, skirt, shoes, wall and floor exactly as in @image1.
@image2 = HAIR ONLY: long dark-brown hair with soft loose waves.
@image3 = ACTION REFERENCE: copy the arm positions, hand positions and the scarf path EXACTLY as in @image3; ignore its colours, skirt and background.

THE ACTION (copy @image3 exactly) - she is threading the scarf down through the back toward her waist:
- A skinny white silk scarf with small black polka dots comes out of the bottom tip of the open back and passes down under the knit gathered at the spine, toward the waist. Above her hand it is a thin twisted strand running straight down the spine line.
- Her RIGHT arm (camera-right) bends behind her back; the right hand is at the small of her back at belt height, on the spine, thumb and index finger pinching that strand where it comes out under the cardigan hem and pulling it down.
- Her LEFT arm (camera-left) hangs straight down beside her hip, slightly behind her; the left hand at upper-thigh height pinches the other end of the scarf and pulls it down.
- Below the hands, two loose scarf ends hang straight down over the satin skirt to above the knee. No knot, no bow yet.
- The gathered knit above the hem is pulled slightly toward the spine by the scarf.

KEEP: baby-pink fine-knit cardigan, buttons on her front only, one white button at the nape, teardrop open back with bare skin and only a thin edge of the white strapless tube top at its tip; slim black belt; light-grey satin maxi skirt; silver ballet flats; tiny pearl stud earrings; plain white wall, light-grey floor; soft even daylight. Hair swept forward over her left shoulder so the whole back stays visible; face not visible.

AVOID: knot or bow, both hands at the back, scarf stretched sideways, scarf around the neck, buttons down the back, square cutout, wide white top in the open back, black hair, hoop earrings, hair covering the back, extra fingers, twisted arms, text.
```


### KF4 클로즈업 — 원본 11.27초 그대로 재현 (1,910자)
분할 화면이 아닌 전체 화면 클로즈업 컷(원본도 이 구간은 클로즈업). 이미지: `@image1` = `kf4_closeup_base.png` (원본 11.27초, 자막 잘라내고 9:16), `@image2` = `keyframes/KF5_single.png` (색·소재 참고)
```
Photoreal vertical 9:16 close-up fashion photo, 2k. Recreate @image1 EXACTLY: the same zoomed-in back view from the upper back to mid-thigh, the same camera angle, crop and scale, the same body position, the same arm and hand positions, the same finger grip, the same scarf path and the same knit folds. Change only colours and materials as listed. @image2 = colour and material reference for the outfit only (pink knit, white tube top, black belt, grey satin skirt); ignore its pose and framing.

KEEP EXACTLY FROM @image1:
- The open back at the top of the frame with bare skin, narrowing to its tip; the knit gathered toward the spine below it.
- The skinny polka-dot scarf: a thin twisted strand comes out of the tip of the open back and runs straight down the spine, under the gathered knit, to her right hand.
- Her right arm (camera-right) bent behind her back; the right hand at the small of her back at belt height, thumb and index finger pinching the scarf strand and pulling it down.
- Her left arm (camera-left) hanging down beside her hip, the left hand at upper-thigh height pinching the other scarf end.
- Two loose scarf ends hanging straight down below the hands. No knot, no bow.

CHANGE ONLY:
- Cardigan: baby pink (#E8BDC7) soft fine knit with a subtle fine vertical rib, no cables; same shape, folds and sleeves.
- Tube top showing inside the open back: white (#F6F5F3) instead of black.
- Belt: slim black leather.
- Skirt: light-grey (#BFC1C6) satin with a soft silvery sheen instead of the cream croc leather; long, falling straight down past the bottom of the frame.
- Scarf: keep it white with small black polka dots.
- Background: plain white matte wall, soft even daylight.
- Remove the ring from her left hand. Natural nails.

AVOID: text, captions, logos, wider framing, full body, face, knot or bow, cable knit, brown, black top, cream leather skirt, extra fingers, warped hands.
```


## 6. 영상 프롬프트 (3클립, 총 10초)

| 클립 | 이미지 (@image1 → @image2 → @image3) | 길이 | 내용 |
|---|---|---|---|
| A | KF1 → KF2 → KF3 | 3초 | 0.4s 스냅(튜브탑) → 아래 단추 2개 → 목선 들어 올리기 |
| B | KF3 → KF4 → KF5 | 4초 | 뒷목 단추 → 180° 뒤돌기 → 1.6s 스냅(스카프) → 허리로 통과 → 리본 |
| C | KF5 → KF5.5 → KF6 | 3초 | 0.3s 스냅(선글라스·후프·가방 + 옆모습) → 정면으로 돌기 |

- 이미지는 모두 합성본(`keyframes/*_composite.png`). KF1~KF3는 아직 확정 전.
- 클립끼리 키프레임이 겹쳐서(KF3, KF5) 이어 붙일 때 끊기지 않음. 프롬프트 강화 끄기.

### 클립 A (2,118자)
```
Reference video, 9:16 split screen, Duration 3 seconds. @image1 is the exact opening frame, @image2 the frame at 0.4s, @image3 the exact closing frame; match each exactly. Locked tripod, two equal panels, the same woman in both, same room and light; framing never changes. Prompt enhancement off.
SNAP: exactly one instant change at 0.4s on the RIGHT panel only - one crisp 2-3 frame snap with slight motion blur; wall, light and LEFT panel continue uninterrupted. Not a scene cut, no reframing.
LEFT PANEL - WEARING: frozen exactly as in @image1 for all 3 seconds; only breathing and blinks. White tank, pink cardigan fully unbuttoned, black belt, grey satin maxi skirt, silver flats.

RIGHT PANEL - STYLING:
0.0-0.4s: standing still exactly as in @image1, same outfit as the left woman.
0.4s SNAP, as in @image2: the white tank is replaced by a white strapless tube top; both hands are at the lowest cardigan button at hip height.
0.4-1.4s: she fastens the lowest button (right hand pinches the button, left hand pushes the buttonhole edge over it), then the button just above it, 3cm higher. Above them the fronts stay open in a V showing the tube top. Head tilted down to her hands.
1.4-2.0s: both hands slide up the two front edges, 25cm, to the top corners of the neckband.
2.0-3.0s: each hand pinches one top corner and lifts it up and back to ear height, 10cm out from each ear; the neckline stretches wide open, the cardigan shoulders slide onto her upper arms, the front edges become a taut deep V down to the two fastened buttons, and the whole cardigan rides up 16cm so its hem clears the belt. She looks at the camera. Ending exactly as in @image3.

PHYSICS: the cardigan is one 52cm garment; when its neckline is lifted, its hem rises by the same amount. Thin knit, soft folds; the satin skirt hangs straight and never changes length; feet stay flat on the floor.

AVOID: scene cuts, reframing, light change, left panel moving or changing, morphing, objects appearing by themselves, hood shape, cardigan pulled over the head, straps on the tube top, skirt length change, extra fingers, face change, text.
```

### 클립 B (2,178자)
```
Reference video, 9:16 split screen, Duration 4 seconds. @image1 is the exact opening frame, @image2 the frame at 1.6s, @image3 the exact closing frame; match each exactly. Locked tripod, two equal panels, the same woman in both, same room and light; framing never changes. Prompt enhancement off.
SNAP: exactly one instant change at 1.6s on the RIGHT panel only - one crisp 2-3 frame snap with slight motion blur; wall, light and LEFT panel continue uninterrupted. Not a scene cut, no reframing.
LEFT PANEL - WEARING: frozen exactly as in @image1 for all 4 seconds; only breathing and blinks.

RIGHT PANEL - STYLING:
0.0-0.8s: from @image1, she brings both top corners behind her neck and fastens the top button at the nape, hands briefly behind her neck, then lowers her arms to her sides.
0.8-1.6s: she turns on the spot to her right, 180 degrees, in small steps, until her back faces the camera; with one hand she sweeps her hair forward over her left shoulder. The back is revealed: one white button at the nape and a teardrop open back from the nape to mid-back.
1.6s SNAP, as in @image2: a white polka-dot scarf is now looped around the knit at the tip of the open back; her hands are at the small of her back holding its two halves, the long ends hanging down over the skirt.
1.6-2.6s: threading - her right hand pulls the scarf strand straight down along the spine, under the gathered knit, toward her waist; her left hand pulls the other end down beside her hip. The knit gathers toward the spine.
2.6-3.6s: both hands at the centre back tie a knot, then a small bow just above the cardigan hem, and pull the loops snug.
3.6-4.0s: her hands drop to her sides; the two tails hang straight down over the skirt. Ending exactly as in @image3.

PHYSICS: light silk drapes and its ends swing then settle vertically; the knit gathers toward the knot; the satin skirt sways slightly during the turn but keeps its length; feet stay on the floor.

AVOID: scene cuts, reframing, left panel moving, morphing, scarf appearing by itself outside the snap, bow at the side or front, buttons down the back, hair covering the back, skirt length change, extra fingers, twisted arms, text.
```

### 클립 C (2,151자)
```
Reference video, 9:16 split screen, Duration 3 seconds. @image1 is the exact opening frame, @image2 the frame at 0.3s, @image3 the exact closing frame; match each exactly. Locked tripod, two equal panels, the same woman in both, same room and light; framing never changes. Prompt enhancement off.
SNAP: exactly one instant change at 0.3s on the RIGHT panel only - one crisp 2-3 frame snap with slight motion blur; wall, light and LEFT panel continue uninterrupted. Not a scene cut, no reframing.
LEFT PANEL - WEARING: frozen exactly as in @image1 for all 3 seconds; only breathing and blinks.

RIGHT PANEL - STYLING:
0.0-0.3s: standing still with her back to the camera, exactly as in @image1.
0.3s SNAP, as in @image2: black cat-eye sunglasses pushed up on her head, thin silver hoop earrings, and her right hand holds the thin strap of a white half-moon mini bag beside her right thigh; she now stands in a three-quarter back view facing the right edge of the frame, head turned over her right shoulder, looking into the lens. The teardrop open back and the polka-dot bow on the spine stay exactly as in @image1.
0.3-1.4s: she holds the look with a soft smile, a gentle hip sway; the bag swings 5cm and settles.
1.4-2.4s: she turns smoothly to her left to face the camera, feet stepping round in place; during the turn her right hand lifts the bag strap up onto her left shoulder.
2.4-3.0s: she settles facing the camera, right hand holding the strap at chest height, the bag at her left hip; the deep V front shows the white tube top and the two fastened buttons at the waist. Calm smile, eyes to camera. Ending exactly as in @image3.

PHYSICS: the bag's weight keeps its strap taut and vertical; the scarf tails swing with the turn and settle; the satin skirt flares slightly and settles at the same length; feet stay on the floor.

AVOID: open back widening, wide white top showing, scarf leaving the back, scene cuts, reframing, left panel moving, morphing, sunglasses or bag appearing outside the snap, sunglasses over the eyes, bag worn crossbody, buttons down the back, bow at the front, skirt length change, extra fingers, face change, text.
```

### 클립 B 분할 (B 대신 사용)
첫 시도(KF4→KF5, 5초)에서 스카프가 등에서 빠져 줄넘기처럼 들리고 트임이 네모로 넓어짐 → B를 둘로 나누고 매는 동작을 최소화.

| 클립 | 이미지 | 길이 |
|---|---|---|
| B1 | KF3 → KF4 | 3초 (2.2초 스냅) |
| B2 | KF4 → KF5 | 2초 (연속, 손동작만) |

B2도 실패하면 편집에서 KF4 0.5초 → KF5로 점프컷 (원본도 이 구간은 점프컷).

#### 클립 B1 (1,702자)
```
Reference video, 9:16 split screen, Duration 3 seconds. @image1 is the exact opening frame, @image2 the exact closing frame; match both exactly. Locked tripod, two equal panels, the same woman in both, same room and light; framing never changes. Prompt enhancement off.
SNAP: exactly one instant change at 2.2s on the RIGHT panel only - one crisp 2-3 frame snap with slight motion blur; wall, light and LEFT panel continue uninterrupted. Not a scene cut, no reframing.
LEFT PANEL - WEARING: frozen exactly as in @image1 for all 3 seconds; only breathing and blinks.

RIGHT PANEL - STYLING:
0.0-0.8s: from @image1, she brings the two top corners she is holding behind her neck and fastens them with the top button at the nape, hands briefly behind her neck, then lowers her arms to her sides.
0.8-2.2s: she turns on the spot to her right, 180 degrees, in small steps, until her back faces the camera; with one hand she sweeps her hair forward over her left shoulder. The back is revealed: one white button at the nape and a teardrop open back from the nape to mid-back, bare skin inside.
2.2s SNAP, as in @image2: a white polka-dot scarf is now looped around the knit at the tip of the open back; her hands are at the small of her back holding its two halves, the long ends hanging down over the skirt. Hold still to 3.0s, ending exactly as in @image2.

PHYSICS: the cardigan length never changes; the satin skirt sways slightly during the turn and settles; feet stay on the floor.

AVOID: scene cuts, reframing, left panel moving, morphing, scarf appearing before the snap, cardigan worn backwards, buttons down the back, square cutout, hair covering the back, skirt length change, extra fingers, text.
```

#### 클립 B2 (1,604자)
```
Reference video, 9:16 split screen, Duration 2 seconds. @image1 is the exact opening frame, @image2 the exact closing frame; match both exactly. Locked tripod, two equal panels, the same woman in both, same room and light. ONE CONTINUOUS TAKE, no cut. Prompt enhancement off.
LEFT PANEL - WEARING: frozen exactly as in @image1 for both seconds; only breathing and blinks.

RIGHT PANEL - STYLING (back to the camera the whole time):
0.0-0.3s: exactly as in @image1: the polka-dot scarf is looped at the tip of the teardrop open back, her hands at the small of her back holding its two halves just below the loop.
0.3-1.4s: small hand movements only, 10cm at most: her fingers fold each half into a loop and pull the knot snug, forming a small bow on the spine just above the cardigan hem. The scarf stays attached at the tip of the open back the whole time; the bow never moves away from the spine.
1.4-2.0s: she lets go and lowers both hands to her sides; the two tails fall straight down over the skirt. Ending exactly as in @image2.

KEEP FIXED THE WHOLE TIME: the teardrop open back with bare skin and only a thin edge of the white tube top at its tip; the nape button; cardigan length and hem; belt; skirt; feet; hair position.

PHYSICS: light silk; the loops hold a soft rounded shape; tails swing a little and settle vertically; the knit gathers at the knot; nothing else moves.

AVOID: scarf leaving the back, scarf held out to the sides, scarf like a rope, open back widening, wide white top showing, square cutout, bow at the side, body turning, left panel moving, morphing, extra fingers, text.
```


## 7. 영상 프롬프트 — 한 번에 11초 (원패스)
이미지 4장: `@image1` = `KF1` 합성본(기본착장, 양쪽 동일), `@image2` = `KF3_composite`(목선 들기), `@image3` = `KF5_composite`(리본 완성 뒷모습), `@image4` = `KF6_composite`(정면 최종). 프롬프트 강화 끄기.
첫 편집에서 나온 문제(왼쪽 변함, 홀터가 일반 가디건으로 돌아감, 흰 튜브탑 띠, 긴 꼬리)를 모두 금지 항목에 넣음.
```
Reference video, 9:16 split screen, Duration 11 seconds. @image1 = opening frame, @image2 = frame at 2.5s, @image3 = frame at 5.0s, @image4 = closing frame; match each exactly. Locked tripod, two equal panels, no divider, same woman in both; framing and light never change.
SNAPS: exactly three instant changes, at 0.3s, 3.2s and 5.4s, on the RIGHT panel only - crisp 2-3 frame snaps, not cuts; everything else is one continuous take.
LEFT PANEL - WEARING: frozen exactly as in @image1 for all 11 seconds: white tank, pink cardigan fully unbuttoned, black belt, grey satin maxi skirt, silver flats. Only breathing and blinks.

RIGHT PANEL - STYLING:
0.0-0.3s: as in @image1, same outfit as the left woman.
0.3s SNAP: the tank becomes a white strapless tube top; both hands at the lowest cardigan button.
0.3-1.5s: she fastens the lowest two buttons only; above them the fronts stay open in a V.
1.5-2.5s: her hands slide up the front edges, pinch the two top corners and lift them to ear height; the neckline opens wide, the shoulders slide onto her upper arms and the whole cardigan rides up 16cm so its hem clears the belt - as in @image2.
2.5-3.2s: she brings both corners behind her neck and buttons them at the nape. The front stays a deep V halter from the sides of the neck to the two fastened buttons at the waist, cropped above the belt; it never returns to a round-neck cardigan.
3.2s SNAP: she now stands with her BACK to the camera, hair over her left shoulder: one button at the nape, a teardrop open back from the nape to mid-back with bare skin and only a thin edge of the tube top at its tip; a white polka-dot scarf is looped at that tip, her hands at the small of her back holding its halves.
3.2-5.0s: small hand movements tie a small bow on the spine just above the cardigan hem; short tails 15cm long; hands drop to her sides - as in @image3.
5.4s SNAP: black cat-eye sunglasses on her head, silver hoops, a white half-moon mini bag held by its strap in her right hand; she stands in a three-quarter back view facing the right edge, looking over her right shoulder into the lens; open back and bow visible.
5.4-7.0s: she holds the look, gentle hip sway.
7.0-8.5s: she turns to face the camera and lifts the bag strap onto her left shoulder.
8.5-11.0s: she holds the front pose exactly as in @image4.

PHYSICS: the cardigan is one 52cm garment - lifting its neckline raises its hem by the same amount; the satin skirt never changes length; scarf tails hang vertically; the bag pulls its strap straight down; feet stay on the floor.

AVOID: left panel moving or changing, scene cuts, reframing, morphing, objects appearing outside the snaps, cardigan reverting to a normal cardigan, crew neckline after 3.2s, wide white band under the open back, long scarf tails, scarf leaving the back, buttons down the back, skirt length change, extra fingers, face change, text.
```
