# 두 번째 착장 (원본 8.80s ~ 12.28s, 약 3.5초) — AI 영상 프롬프트

원본 구조: 세로 9:16(720x1280) **좌우 분할 화면**. 같은 방에서 따로 찍은 영상 두 개를 360px씩 나란히 붙인 것.
12.28s부터는 화면이 어두워지고 인스타그램 로고가 뜨는 엔딩이라 제외.

---

## A. 한 번에 생성할 때 (분할 화면 전체)

```
Vertical 9:16 split-screen video, 3.5 seconds, 30fps. Two separate full-body shots placed side by side, each filling exactly half the frame width, divided by a hard vertical seam in the center (no blending, no transition). Both halves: locked-off static camera on a tripod at chest height, straight-on, no zoom, no pan, no camera shake. Same room in both halves.

ROOM (identical in both halves): back wall of dark reddish-brown vertical wood-grain veneer panels (walnut/mahogany tone). Floor: light honey-oak laminate planks running from camera toward the wall, glossy, with a thin white baseboard where floor meets wall. Across the top of the wall: a horizontal garland of green ivy leaves hung in shallow swags; small pink and pale-blue star stickers scattered just above it; a small round green wreath with a red ribbon bow hanging at the top center of each half; below the garland a string of round pastel felt-ball lights (pink, mint, baby blue, white) drooping in a gentle curve. Right edge of each half: a white vertical door frame / window strip with bright daylight, and a narrow white plastic multi-drawer storage tower with clear drawers, on small black wheels, with a small green mushroom-shaped lamp on top. Soft natural daylight coming from frame right, warm white balance, soft shadows.

LEFT HALF — young East Asian woman, slim, long straight dark-brown hair to mid-back with a side part and soft face-framing waves, natural makeup, small hoop earrings. Outfit: baby-pink loose open-knit (pointelle) cropped cardigan worn open, long sleeves flaring and covering half the hands; under it a chartreuse/lime-green satin strapless top, gathered at the bust, flowing A-line and ending in a ruffled tier at the hip; a pale-pink floral-print (white base, small rose-pink flowers) two-tier ruffled mini skirt peeking below the top; white frilled crew socks slouched at the ankle; lemon-yellow chunky low-top sneakers with thick yellow soles. A soft pastel butter-yellow slouchy hobo shoulder bag hangs from her RIGHT shoulder, resting at her hip.
Motion (one continuous slow spin in place, clockwise as seen from above, feet stepping in small steps, no jump cuts):
0.0s she stands in left-facing profile (face looking toward frame left, her right hand lightly touching the white cabinet edge on frame right) →
0.0–0.5s she rotates away from camera to a full back view →
0.5–1.3s she holds the back view, arms hanging slightly away from her body with flared sleeves, gentle hip sway, the yellow bag visible on the frame-right side of her back →
1.3–1.8s she keeps rotating the same direction through a right-facing profile, glancing over her shoulder at camera →
1.8–2.1s she arrives facing camera, head slightly tilted, smiling →
2.1–2.6s she lifts her LEFT hand (frame right) and covers her mouth with her pink sleeve, a shy giggle →
2.6–3.5s she raises the same left hand up beside her head (frame right) and waves with an open palm toward camera, smiling; her right arm stays down with the yellow bag at her right hip.

RIGHT HALF — young East Asian woman, slim, long dark-brown hair to chest/mid-back with face-framing layers, natural makeup. Outfit: pale lavender/lilac fine-rib fitted cropped cardigan with long sleeves, worn open; under it a chartreuse/lime-green satin strapless top with ruffled tiers at the hem (a tiered skirt worn as a top), with a dark-brown leather belt wrapped horizontally around the top edge across the chest, rectangular gold buckle slightly to frame right of center; high-waisted dark chocolate-brown wide-leg trousers, floor length, pooling over the shoes; olive/moss-green suede round-toe flats. A dark plum-brown (oxblood) leather hobo/tote bag on a long strap hangs from her RIGHT shoulder.
Motion (one continuous slow spin in place, counter-clockwise as seen from above — the mirror of the left woman):
0.0s she stands in a three-quarter back view turned toward frame right, arms slightly out from her sides →
0.0–0.4s she rotates to a full back view →
0.4–1.3s she holds the back view, relaxed hip sway, hands open and slightly away from her hips, the plum bag on the frame-right side of her back →
1.3–1.8s she keeps rotating the same direction through a left-facing three-quarter view, looking back at camera over her shoulder, the bag swinging to her front →
1.8–2.1s she faces camera, her right hand (frame left) held out low beside her hip, palm down, fingers spread →
2.1–3.5s standing facing camera, she raises her LEFT hand (frame right) to the side of her face near her ear/hair and gives a small cute wave, smiling softly; right hand stays low and out to the side.

Both women move at the same relaxed tempo, fabric reacts naturally (satin ruffles swing, skirt tiers bounce slightly, hair sways). All clothing, bag, shoe colors and positions stay exactly constant throughout.
```

### Negative prompt
```
morphing, warping, melting, flickering, face changing, identity drift, clothing changing color or shape, extra limbs, extra fingers, merged hands, bag switching shoulders, objects appearing or disappearing, background changing, camera movement, zoom, pan, shake, cuts, crossfade between halves, text, watermark, logo, subtitles, blur, low resolution
```

---

## B. 정확도를 최대로 올리는 방법 (추천)

1. **반쪽씩 따로 생성**: 위 프롬프트에서 ROOM + LEFT HALF만 / ROOM + RIGHT HALF만 넣어 각각 9:16 → 원본처럼 나중에 편집에서 좌우로 붙이기. 한 영상에 두 사람을 동시에 생성하면 옷·가방이 섞이는 오류가 크게 늘어남.
2. **Image-to-Video 사용**: `L_start.png`, `R_start.png`를 시작 프레임으로, (모델이 지원하면) `L_end.png`, `R_end.png`를 끝 프레임으로 지정.
3. 오른쪽 화면의 `@GOWEAR.TRANG_` 인스타 로고 텍스트는 AI로 만들지 말고 편집에서 얹기.
4. 동작 참조가 가능한 모델(모션 컨트롤 등)이면 `reference_clip.mp4`를 모션 레퍼런스로 넣기.
