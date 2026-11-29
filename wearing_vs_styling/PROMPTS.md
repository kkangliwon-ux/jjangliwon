# WEARING vs STYLING — 릴스 제작 프롬프트 팩

레퍼런스: 업로드 영상 (720×1280, 9:16, 30fps, 14.8초, 분할 화면 1컷 고정 촬영)
원본 구성: 왼쪽 "2018"(그대로 입은 상태, 거의 정지) / 오른쪽 "2026"(같은 아이템을 하나씩 바꿔 스타일링)
→ 이번 릴스: **왼쪽 = WEARING(그냥 입기) / 오른쪽 = STYLING(스타일링)**

> 프롬프트는 영어로 썼습니다. Kling·Veo·Sora·Runway·Higgsfield·Midjourney·Nano Banana 등 대부분의 생성기는 영어에서 동작·물리 지시를 가장 정확하게 따릅니다.
> 원본의 브랜드 로고(NY 캡, N 로고 스니커즈, 위빙 가방 브랜드)는 일반적인 표현으로 바꿨습니다. 실제 협찬 아이템이 있으면 해당 부분만 바꿔 넣으세요.

---

## 0. 원본 영상 분석 요약

### 0-1. 화면 레이아웃 (고정값)
> ⚠️ 배경은 원본 방(커튼·액자·카펫) 대신 **제공 이미지의 베이지 석재 벽 + 스톤 타일 바닥**으로 교체했습니다. 아래 표의 배경·조명 행은 원본 기록용이고, 실제 프롬프트는 2장 SCENE LOCK을 따릅니다.

| 요소 | 위치 (720×1280 기준) | 상세 |
|---|---|---|
| 카메라 | 고정 삼각대, 움직임 없음 | 렌즈 높이 약 1.0–1.1m(허리~골반 높이), 정면, 약 26mm 상당 광각, 수평 유지 |
| 타이틀 텍스트 | 상단 중앙, y≈8% | 검정 산세리프 볼드 "Are Your Outfits Dated?" → **"Wearing vs Styling"** 으로 교체 |
| 라벨 | y≈11.5%, x≈25% / x≈75% | 검정 세리프 소문자 "2018" "2026" → **"wearing" / "styling"** |
| 왼쪽 인물 | 중심 x≈25%, 머리끝 y≈33%, 발 y≈88% | 전신, 정면, 화면 높이의 약 55% |
| 오른쪽 인물 | 중심 x≈75%, 같은 크기·같은 바닥선 | 동일 인물(합성) |
| 배경 좌측 | x 0–20% | 바닥~천장 베이지 린넨 핀치플리츠 커튼, 커튼봉 상단 |
| 배경 중앙 | x 25–37%, y 26–40% | 얇은 실버/샴페인 액자, 크림 바탕에 갈색 곡선 추상 라인 드로잉 |
| 벽/바닥 | — | 연회색 벽, 흰색 걸레받이, 오른쪽 아래 벽 콘센트, 회베이지 무늬 카펫 |
| 조명 | 왼쪽 창(커튼 쪽)에서 부드러운 자연광 | 그림자는 오른쪽 뒤로 약하게, 색온도 약 5000K, 저대비 |

### 0-2. 착장
**공통 출발 착장 (WEARING / 0초 오른쪽도 동일)**
- 상의: 오버사이즈 화이트 코튼 크루넥 티셔츠(어깨선 내려옴, 엉덩이까지 길이, 넣지 않음)
- 아우터: 연회색 미세 스트라이프 오버사이즈 버튼다운 셔츠, 단추 전부 풀고 소매 팔꿈치 아래로 걷음
- 하의: 블랙 립니트 미디 펜슬 스커트, 종아리 중간 길이, **옆트임**(오른쪽 허벅지 옆)
- 신발: 미니멀 화이트 가죽 로우탑 스니커즈
- 가방: 아이보리 미니 돔(볼링) 크로스백, 가는 끈을 몸에 사선으로
- 액세서리: 블랙 렌즈 금속테 선글라스 (원본 모델의 단발·레드립은 사용하지 않음 → 제공 모델 기준)

**최종 스타일링 착장 (STYLING / 14초 오른쪽)**
- 상의: 딱 붙는 화이트 베이비 티(짧은 캡슬리브, 허리선 길이, 스커트에 넣음)
- 아우터: 연회색 크롭 크루넥 니트 가디건, 단추 전부 잠금, 허리선 길이, 소매 손목까지
- 하의: 같은 블랙 니트 스커트를 **허리 한 번 접어 올리고 돌려서 트임을 정면 중앙으로** (트임이 허벅지 중간까지)
- 신발: 화이트+실버/그레이 레트로 러닝 스니커즈(청키 솔)
- 헤어: **모자 없이 머리를 묶음** — 미디엄 높이 슬릭 포니테일, 검정 헤어끈, 관자놀이 잔머리 (원본은 크림 볼캡이었으나 어색해서 제외)
- 가방: 블랙 위빙(엮은) 레더 이스트웨스트 토트, 손으로 들기
- 액세서리: 블랙 선글라스, 왼손목 블랙 스마트워치 (이어링·목걸이는 모델 고정값)

### 0-3. 1초 단위 프레임 분석 (0.5초 보조)
| 시간 | 왼쪽 WEARING (착장 고정, 잔동작만) | 오른쪽 STYLING (변화) | 오른쪽 착장 상태 |
|---|---|---|---|
| 0.0 | 오른손 정수리 머리 쓸어올림, 왼손 가방끈, 체중 오른발 | 오른손으로 선글라스 벗어 몸 오른쪽 아래로 내림, 고개 왼쪽 기울임, 입술 살짝 벌림 | 출발 착장 |
| 0.5 | 오른손 귀 뒤로 머리 넘김 | 크로스백 끈을 머리 위로 들어 벗음 | 가방 벗는 중 |
| 1.0 | 머리 넘긴 채 고개 살짝 왼쪽 | 셔츠를 어깨 뒤로 넘겨 벗음, 셔츠가 등 뒤에서 펄럭, 가방은 오른쪽 바닥으로 떨어짐 | 셔츠 벗는 중 |
| 1.5 | 양손 가방 앞, 정면 응시 | 셔츠를 왼쪽 아래로 던짐(무릎 높이 공중), 오버핏 티+스커트 | 셔츠 X |
| 2.0 | 턱 당기고 정면 | 오른쪽 스니커즈 벗음(오른발 맨발), 오른손 아래로 | 신발 한 짝 |
| 2.5 | 정면 | 왼무릎 높이 들고 상체 숙여 오른손으로 왼쪽 신발 벗김 | 신발 X, 맨발 |
| 3.0 | 양손 허리, 고개 살짝 왼쪽 | 새 화이트 베이비티를 양 어깨 잡고 몸 앞에 펼쳐 보여줌(몸통 가림) | 티 교체 준비 |
| 3.5 | 같음 | 같음, 티 살짝 흔들림 | |
| 4.0 | 오른손 머리 털기, 고개 오른쪽 | 베이비티 입고 양손으로 밑단 아래로 당김(팔꿈치 바깥) | 베이비티 |
| 4.5 | 머리 넘김 | 양손 허리 옆선 정리 | |
| 5.0 | 정면, 양손 가방 옆 | 차렷 자세로 정면, 베이비티 인넣, 맨발 | 베이비티+스커트(트임 안 보임) |
| 5.5 | 같음 | 같음 | |
| 6.0 | 고개 숙여 가방 봄, 머리카락 앞으로 쏟아짐 | 양 엄지를 허리밴드에 넣고 한 번 접어 내림, 트임이 오른쪽 앞으로 보이기 시작 | 스커트 접기·회전 |
| 6.5 | 고개 숙인 채 | 양손 허리에 얹음, 트임 정면 중앙, 허벅지 중간까지 | 트임 정면 |
| 7.0 | 고개 숙인 채 가방 만짐 | 오른팔 머리 위로 들어 회색 가디건을 망토처럼 휘둘러 어깨에 걸침(천 오른쪽 공중) | 가디건 걸치는 중 |
| 7.5 | 고개 듦 | 양팔 벌려 소매에 팔 넣음, 가디건 열림 | |
| 8.0 | 한손 허리, 턱 들고 입술 내밀기 | 가슴 앞에서 단추 잠금 | |
| 8.5 | 같음 | 단추 다 잠그고 오른손으로 왼쪽 소매 정리 | 크롭 가디건 |
| 9.0 | 오른손 셔츠 앞섶 잡음 | 실버 스니커즈 한 쌍을 양손에 하나씩 뒤꿈치 잡고 허리 높이로 보여줌, 맨발 | 신발 준비 |
| 9.5 | 같음 | 같음 | |
| 10.0 | 양손 허리, 시선 옆 | 오른무릎 들고 상체 숙여 양손으로 오른쪽 신발 신음, 카메라 봄 | 신발 신는 중 |
| 10.5 | 같음 | 왼발 이미 신음, 오른발 마무리 | |
| 11.0 | 오른손 셔츠 깃 정리 | 양손으로 크림 볼캡 씀(오른손 챙, 왼손 정수리) | 캡 |
| 11.5 | 같음 | 선글라스 착용, 블랙 위빙 토트를 오른쪽 아래로 들고 등장 | 토트 |
| 12.0 | 오른손 귀/머리 | 토트를 허리 앞으로 들어올림, 오른손 선글라스 | |
| 12.5 | 같음 | 토트 오른손에 늘어뜨림, 왼손 허벅지 트임 위 | |
| 13.0 | 손 목 옆, 고개 왼쪽 옆모습 | 토트 오른손 엉덩이 앞, 왼무릎 앞으로 굽혀 트임 사이로 다리 노출(체중 오른발) | 최종 포즈 |
| 13.5 | 같음 | 같음 미세 변화 | |
| 14.0 | 손 목, 시선 왼쪽 아래 | 토트 낮게 들고 오른손 허벅지, 무릎 앞으로 → 종료 | 최종 착장 |

**핵심 리듬**: 오른쪽은 약 1.5–2초마다 "아이템 1개 교체" 비트 (가방·셔츠 → 신발 → 티 → 스커트 → 가디건 → 스니커즈 → 캡 → 토트, ※ 이번 릴스는 캡 대신 머리 묶기). 왼쪽은 같은 시간 동안 머리 만지기·가방 만지기만 반복해서 "그냥 입은 것"과 대비.
**편집 트릭**: 티 교체(3.0s), 스커트 트임(6.0s), 가디건(7.0s), 스니커즈(9.0s), 토트(11.5s)는 숨은 점프컷입니다. 생성 시 "2~3프레임 스냅 컷 + 모션블러"로 지시합니다.

---

## 1. 키프레임 몇 장이 좋을까? (의견)

**추천: 7장.** 오른쪽 착장이 바뀌는 "상태"마다 1장씩입니다.

| # | 시간 | 오른쪽 상태 |
|---|---|---|
| K1 | 0.0s | 양쪽 동일 출발 착장 (마스터 이미지) |
| K2 | 2.5s | 셔츠·가방 벗음, 신발 벗는 중 |
| K3 | 5.0s | 베이비티 인넣 + 맨발 |
| K3.5 | (5.8s) | 허리 접고 양손으로 허리밴드 잡음, 트임 옆 — C3 점프컷용 추가 |
| K4a | (5.8s) | K3.5와 동일, 트임만 정면 — C3 점프컷용 추가 |
| K4 | 6.5s | 스커트 접고 트임 정면 |
| K5 | 8.5s | 크롭 가디건 잠금 |
| K6 | 11.0s | 스니커즈 + 머리 묶기(포니테일) |
| K7 | 14.0s | 토트 + 선글라스 최종 포즈 |

이유:
1. **착장 상태 하나 = 키프레임 하나**여야 AI가 옷을 멋대로 섞지 않습니다. 키프레임 사이 간격이 3초를 넘으면 중간에 옷 모양·단추 개수·트임 위치가 흔들립니다.
2. **Wan 3.0 레퍼런스 모드**: 클립마다 `@image1` = 시작 키프레임, `@image2` = 끝 키프레임 두 장만 넣어서 6클립을 만들고 이어 붙입니다(4-B).
3. 키프레임 안에 모델과 배경이 이미 들어 있으니 영상 단계에서는 모델 이미지를 따로 넣지 않습니다.

- **최소 구성 4장**(K1, K3, K5, K7): 5초 클립 3개(0–5, 5–10, 10–15)만 만들 때. 중간 변화(신발, 스커트, 머리 묶기)는 프롬프트에만 의존하므로 실패 확률이 높습니다.
- **추가 권장 1장 — 아이템 레퍼런스 시트**(K0): 출발 착장과 최종 착장의 모든 아이템을 흰 배경에 펼친 이미지입니다. `@image` 레퍼런스로 같이 넣으면 옷 디테일이 잘 유지됩니다.

### 제작 순서 (일관성 핵심)
1. **K1을 먼저 완성**합니다. 제공 모델 이미지(`model_reference.webp`)를 얼굴·체형 레퍼런스로 넣고, 배경은 이 이미지를 따르고 옷만 프롬프트대로 바뀌게 합니다. 모델 이미지를 그대로 편집 입력으로 쓰면 원래 옷과 포즈가 남기 쉬우니 **K1만큼은 "레퍼런스(캐릭터) 이미지" 칸**에 넣으세요.
2. K2~K7은 **K1을 입력 이미지로 넣고 편집(image edit)** 방식으로 만듭니다: "배경, 카메라, 왼쪽 인물은 그대로, 오른쪽 인물만 ○○로 변경".
3. 왼쪽 인물은 K1에서 팔·머리 위치만 조금씩 바꿉니다(옷은 절대 안 바뀜).
4. 텍스트(타이틀·라벨)는 **생성하지 말고 편집 앱에서 얹으세요.** AI가 만든 글자는 프레임마다 흔들립니다. 프롬프트에도 "no text"를 넣어 두었습니다.
5. (선택, 고품질 방식) 분할 화면에서 동일 인물 2명은 AI가 자주 섞습니다. 잘 안 되면 **한 명이 서 있는 9:16 영상을 왼쪽/오른쪽 따로 생성해 CapCut에서 반씩 잘라 붙이세요**(원본도 이렇게 합성한 영상입니다). 이 경우 아래 프롬프트에서 해당 쪽 인물 블록만 사용하면 됩니다.

---

## 2. 공통 고정 블록 (참고·수정용)
> 3장(이미지)·4장(영상)의 모든 프롬프트에 **이미 포함**돼 있습니다. 따로 붙일 필요 없고, 값을 바꾸고 싶을 때 기준으로 보세요. 바꾸면 3·4장의 같은 문장도 함께 바꿔야 합니다.

### [SCENE LOCK] (배경 = 제공 이미지)
```
Vertical 9:16 split-screen fashion reel, 1080x1920, 30fps. One continuous locked-off tripod shot, absolutely no camera movement, no zoom, no pan, no handheld shake. Camera at hip height (1.05 m), perfectly level, frontal, 26mm-equivalent lens, deep focus, both full bodies sharp head to toe. Minimal architectural interior matching the background of @image1: the back wall is a seamless warm greige limestone-textured plaster surface with soft cloudy mottling and very fine pores, matte finish; no artwork, no outlets, no windows, no curtains, no furniture. At the far left edge (0–6% of frame width) a perpendicular side wall in the same stone forms a clean inside corner, marked by a thin vertical recessed shadow line. The wall meets the floor along a crisp straight horizontal line at 77% of frame height, with a slim recessed shadow gap and no baseboard. Floor: large-format square light beige-grey stone tiles (about 60 cm) with soft cloudy veining, matte-honed finish and hairline grout lines receding in gentle perspective. Lighting: soft, even, diffused frontal daylight as if from a large overcast window behind the camera, about 5200K neutral-warm, very low contrast, no hard shadows, only soft contact shadows under each foot and faint soft shading in the left corner. Clean, calm beige monochrome look, realistic smartphone-creator footage, true-to-life skin texture, no beauty filter. No text, no captions, no logos, no watermark.
```

### [CHARACTER LOCK] (동일 인물 2명 · 모델 이미지 기준)
> 레퍼런스 이미지 칸에 `model_reference.webp`(제공 모델)를 **얼굴·헤어·체형 기준으로만** 넣으세요.
> 같은 이미지가 **배경 레퍼런스**도 겸합니다(베이지 석재 벽 + 스톤 타일 바닥). 이미지 속 옷(블랙 가디건+셔츠+미니스커트 / 캐미+와이드 데님)만 **따르지 않도록** 아래 문장에 명시했습니다.

```
@image1 is the model and background reference: match the woman's identity (face, hair, skin tone, body proportions) and the room from @image1; do NOT copy its clothing, shoes or poses; clothing comes from the outfit description.
The same woman appears twice side by side (identical twin composite), exactly matching @image1: East Asian woman in her mid-20s, tall and slender with long legs and narrow shoulders, about 168 cm; fair, clear porcelain skin with a soft natural glow; long dark-brown hair falling past the chest in soft loose waves with a centre part and face-framing front strands; soft natural straight brows, gentle almond eyes, small nose, soft rosy-pink lips, calm soft smile; minimal natural makeup; small silver hoop earrings and a delicate thin gold pendant necklace; natural short nails.
LEFT figure centred at 25% frame width, RIGHT figure centred at 75% frame width; both standing on the same floor line (feet at 88% frame height, top of head at 30% frame height), same scale, about 1.2 m apart, facing camera. Faces, hair length and wave pattern, and body stay identical between the two figures and consistent in every frame; long hair moves with gravity and settles over the shoulders.
```

### [OUTFIT A — WEARING] (왼쪽 전체 시간 / 오른쪽 0초)
```
Outfit A: oversized white heavyweight cotton crew-neck T-shirt, dropped shoulders, hip length, worn untucked and loose; over it an unbuttoned oversized light-grey fine-pinstripe cotton button-down shirt, sleeves loosely pushed below the elbows, shirt hem at upper thigh, open front hanging straight; black ribbed-knit midi pencil skirt, mid-calf length, high elastic waistband, side slit on the right thigh; minimal white smooth-leather low-top sneakers; small ivory smooth-leather dome bag with a thin strap worn crossbody from left shoulder to right hip; black-lens thin-metal-frame sunglasses.
```

### [OUTFIT B — STYLING] (오른쪽 최종)
```
Outfit B: fitted white cotton baby tee with short cap sleeves, waist length, neatly tucked in; light-grey cropped crew-neck knit cardigan, all buttons fastened, hem ending exactly at the natural waist, sleeves to the wrist; the same black ribbed-knit midi skirt with the waistband folded over once and the skirt rotated so the slit sits centre-front, slit opening to mid-thigh; retro white-and-silver chunky running sneakers with grey suede overlays; no hat — hair tied in a sleek mid-height ponytail with a thin black hair tie; black woven-leather east-west tote bag with two short handles, carried in the hand; black sunglasses; slim black smartwatch on the left wrist.
```

### [PHYSICS LOCK]
```
Physically accurate motion and cloth simulation: real gravity and inertia, garments have correct weight — cotton shirt is light and billows then settles in about 0.6 s, ribbed knit skirt is heavy and swings slowly with a slight lag behind the hips, knit cardigan drapes softly, sneakers drop straight down and bounce once on the carpet. Fabric never clips through the body, hands grip garments with visible finger contact, no extra fingers, no morphing of garments, button count and slit position stay constant once set. Feet stay planted on the floor unless lifted deliberately; no sliding or floating. Hair moves with head turns and settles naturally.
```

### [NEGATIVE] (네거티브 입력란이 있는 툴)
```
camera movement, zoom, cut to close-up, extra people, merged figures, twins with different faces, outfit swapping between left and right, warped hands, extra fingers, floating objects, clothing clipping, melting fabric, text, subtitles, logos, brand marks, watermark, oversaturated, beauty filter, plastic skin, blur, low resolution, distorted legs, missing feet
```

---

## 3. 키프레임 이미지 프롬프트 (7장 + 아이템 시트)

각 프롬프트는 **그대로 복사해서 바로 쓰는 완성본**입니다. 카메라, 배경, 모델, 레이아웃, 착장, 포즈, 물리, 금지 항목이 전부 들어 있어요.
- 레퍼런스는 `@image` 태그로 지정합니다. **업로드 순서 = 번호**예요.
  - K1: `@image1` = `model_reference.webp` (모델 얼굴·체형 + 배경. 옷은 따르지 않음)
  - K2~K7: `@image1` = `model_reference.webp`, `@image2` = 완성된 K1 (배경·구도·왼쪽 인물 고정용)
- Midjourney처럼 글자 수 제한이 있는 툴에서는 Physics/Avoid 문단부터 줄이세요. 배경과 착장 문단은 남겨야 일관성이 유지됩니다.

### K0 — 아이템 레퍼런스 시트 (선택)
```
Clean flat-lay product reference sheet on a pure white seamless background, soft even top light, no text. Two rows. Top row (Outfit A): oversized white crew-neck T-shirt, oversized light-grey fine-pinstripe button-down shirt, black ribbed-knit midi pencil skirt with side slit, minimal white leather low-top sneakers, small ivory dome crossbody bag, black thin-metal sunglasses. Bottom row (Outfit B): fitted white baby tee, light-grey cropped crew-neck knit cardigan with 6 buttons, the same black ribbed-knit skirt shown with waistband folded and slit at centre-front, retro white-and-silver chunky running sneakers with grey suede overlays, thin black hair tie, black woven-leather east-west tote, black sunglasses, slim black smartwatch. All items true scale relative to each other, photorealistic fabric texture, no logos.
```

### K1 — 0.0s 출발 (마스터)
```
Photorealistic vertical 9:16 full-body fashion photograph, 1080x1920, a single still frame from a split-screen styling reel. Locked tripod, camera at hip height (1.05 m), perfectly level and frontal, 26mm-equivalent lens, deep focus, both full bodies sharp from head to toe, nothing cropped. Clean, calm beige monochrome look, true-to-life skin texture, no beauty filter.

Background: Minimal architectural interior matching the background of @image1: the back wall is a seamless warm greige limestone-textured plaster surface with soft cloudy mottling and very fine pores, matte finish; no artwork, no outlets, no windows, no curtains, no furniture. At the far left edge (0–6% of frame width) a perpendicular side wall in the same stone forms a clean inside corner, marked by a thin vertical recessed shadow line. The wall meets the floor along a crisp straight horizontal line at 77% of frame height, with a slim recessed shadow gap and no baseboard. Floor: large-format square light beige-grey stone tiles (about 60 cm) with soft cloudy veining, matte-honed finish and hairline grout lines receding in gentle perspective. Lighting: soft, even, diffused frontal daylight as if from a large overcast window behind the camera, about 5200K neutral-warm, very low contrast, no hard shadows, only soft contact shadows under each foot and faint soft shading in the left corner.

Model: @image1 is the model and background reference: match the woman's identity (face, hair, skin tone, body proportions) and the room from @image1; do NOT copy its clothing, shoes or poses. The same woman appears twice side by side (identical twin composite), exactly matching @image1: East Asian woman in her mid-20s, tall and slender with long legs and narrow shoulders, about 168 cm; fair, clear porcelain skin with a soft natural glow; long dark-brown hair falling past the chest in soft loose waves with a centre part and face-framing front strands; soft natural straight brows, gentle almond eyes, small nose, soft rosy-pink lips; minimal natural makeup; small silver hoop earrings and a delicate thin gold pendant necklace; natural short nails. Both faces, hair and bodies are identical to each other.

Layout: LEFT figure centred at 25% of frame width, RIGHT figure centred at 75%; both stand on the tile floor about 0.6 m in front of the wall with feet at 88% of frame height and the top of the head at 30% of frame height, same scale, about 1.2 m apart, bodies facing camera. The top 25% of the frame is clean empty wall, reserved for text added later in editing.

LEFT figure (WEARING) wears: oversized white heavyweight cotton crew-neck T-shirt with dropped shoulders, hip length, untucked and loose; over it an unbuttoned oversized light-grey fine-pinstripe cotton button-down shirt, sleeves loosely pushed below the elbows, hem at upper thigh, open front hanging straight; black ribbed-knit midi pencil skirt, mid-calf length, high elastic waistband, side slit on the right thigh; minimal white smooth-leather low-top sneakers; small ivory smooth-leather dome bag on a thin strap worn crossbody from left shoulder to right hip; black-lens thin-metal-frame sunglasses on her face. Pose: weight on her right leg, right hand resting on top of her head with fingers sliding into her hair, left hand holding the bag strap at the waist, chin slightly down, looking at camera.

RIGHT figure (STYLING) wears exactly the same outfit: oversized white heavyweight cotton crew-neck T-shirt with dropped shoulders, hip length, untucked and loose; over it an unbuttoned oversized light-grey fine-pinstripe cotton button-down shirt, sleeves loosely pushed below the elbows, hem at upper thigh, open front hanging straight; black ribbed-knit midi pencil skirt, mid-calf length, high elastic waistband, side slit on the right thigh; minimal white smooth-leather low-top sneakers; small ivory smooth-leather dome bag on a thin strap worn crossbody from left shoulder to right hip. Pose: weight on her left leg, right arm extended down and slightly out to her right holding the black-lens thin-metal-frame sunglasses (just removed) at hip height between thumb and index finger, left hand on the bag at her right hip, head tilted to her right, lips slightly parted, eyes to camera. Both shirt fronts hang straight, both skirts still, all four sneakers flat on the floor.

Physics and anatomy: each body's weight sits over its supporting foot with a believable centre of mass; feet make solid contact with the tiles and cast soft contact shadows; garments hang under real gravity with true fabric weight (crisp light cotton shirting, soft cotton jersey tees, heavy ribbed knit skirt that hugs the hips and drapes straight, soft fine-gauge knit cardigan); folds and tension follow the pose and fabric never clips through skin; hands have five correctly jointed fingers with visible contact and grip on anything they hold; long hair falls naturally with gravity over the shoulders.

Avoid: any text, letters, captions, logos, brand marks or watermark; curtains, artwork, outlets or furniture; extra people; the two figures looking different from each other; clothing or shoes from @image1; warped hands, extra fingers, distorted or missing limbs or feet, floating objects, clothing clipping, plastic skin, oversaturation, blur.
```

### K2 — 2.5s 벗기
```
@image2 is the master keyframe K1: keep the background, lighting, camera framing, scale and floor positions, the LEFT figure's outfit and both faces exactly as in @image2; change only the poses and the RIGHT figure's outfit as described below.

Photorealistic vertical 9:16 full-body fashion photograph, 1080x1920, a single still frame from a split-screen styling reel. Locked tripod, camera at hip height (1.05 m), perfectly level and frontal, 26mm-equivalent lens, deep focus, both full bodies sharp from head to toe, nothing cropped. Clean, calm beige monochrome look, true-to-life skin texture, no beauty filter.

Background: Minimal architectural interior matching the background of @image1: the back wall is a seamless warm greige limestone-textured plaster surface with soft cloudy mottling and very fine pores, matte finish; no artwork, no outlets, no windows, no curtains, no furniture. At the far left edge (0–6% of frame width) a perpendicular side wall in the same stone forms a clean inside corner, marked by a thin vertical recessed shadow line. The wall meets the floor along a crisp straight horizontal line at 77% of frame height, with a slim recessed shadow gap and no baseboard. Floor: large-format square light beige-grey stone tiles (about 60 cm) with soft cloudy veining, matte-honed finish and hairline grout lines receding in gentle perspective. Lighting: soft, even, diffused frontal daylight as if from a large overcast window behind the camera, about 5200K neutral-warm, very low contrast, no hard shadows, only soft contact shadows under each foot and faint soft shading in the left corner.

Model: @image1 is the model and background reference: match the woman's identity (face, hair, skin tone, body proportions) and the room from @image1; do NOT copy its clothing, shoes or poses. The same woman appears twice side by side (identical twin composite), exactly matching @image1: East Asian woman in her mid-20s, tall and slender with long legs and narrow shoulders, about 168 cm; fair, clear porcelain skin with a soft natural glow; long dark-brown hair falling past the chest in soft loose waves with a centre part and face-framing front strands; soft natural straight brows, gentle almond eyes, small nose, soft rosy-pink lips; minimal natural makeup; small silver hoop earrings and a delicate thin gold pendant necklace; natural short nails. Both faces, hair and bodies are identical to each other.

Layout: LEFT figure centred at 25% of frame width, RIGHT figure centred at 75%; both stand on the tile floor about 0.6 m in front of the wall with feet at 88% of frame height and the top of the head at 30% of frame height, same scale, about 1.2 m apart, bodies facing camera. The top 25% of the frame is clean empty wall, reserved for text added later in editing.

LEFT figure (WEARING) wears: oversized white heavyweight cotton crew-neck T-shirt with dropped shoulders, hip length, untucked and loose; over it an unbuttoned oversized light-grey fine-pinstripe cotton button-down shirt, sleeves loosely pushed below the elbows, hem at upper thigh, open front hanging straight; black ribbed-knit midi pencil skirt, mid-calf length, high elastic waistband, side slit on the right thigh; minimal white smooth-leather low-top sneakers; small ivory smooth-leather dome bag on a thin strap worn crossbody from left shoulder to right hip; black-lens thin-metal-frame sunglasses on her face. Pose: standing relaxed, both hands lightly holding the ivory bag in front of her hips, looking at camera.

RIGHT figure (STYLING): the grey shirt, sunglasses and ivory bag have been removed and are out of frame. She wears only the oversized white heavyweight cotton crew-neck T-shirt (hip length, untucked) over the black ribbed-knit midi pencil skirt with its slit on the right side; her right foot is bare; a minimal white leather low-top sneaker is half pulled off her left heel. Pose: balancing on her bare right foot, left knee lifted to hip height, torso leaning forward about 25 degrees, right hand pulling the sneaker off her left heel, left arm out to the side for balance, hair swinging forward, playful expression toward camera. The skirt hem is stretched taut across the lifted knee and the side slit gapes slightly.

Physics and anatomy: each body's weight sits over its supporting foot with a believable centre of mass; feet make solid contact with the tiles and cast soft contact shadows; garments hang under real gravity with true fabric weight (crisp light cotton shirting, soft cotton jersey tees, heavy ribbed knit skirt that hugs the hips and drapes straight, soft fine-gauge knit cardigan); folds and tension follow the pose and fabric never clips through skin; hands have five correctly jointed fingers with visible contact and grip on anything they hold; long hair falls naturally with gravity over the shoulders.

Avoid: any text, letters, captions, logos, brand marks or watermark; curtains, artwork, outlets or furniture; extra people; the two figures looking different from each other; clothing or shoes from @image1; warped hands, extra fingers, distorted or missing limbs or feet, floating objects, clothing clipping, plastic skin, oversaturation, blur.
```

### K3 — 5.0s 베이비티
```
@image2 is the master keyframe K1: keep the background, lighting, camera framing, scale and floor positions, the LEFT figure's outfit and both faces exactly as in @image2; change only the poses and the RIGHT figure's outfit as described below.

Photorealistic vertical 9:16 full-body fashion photograph, 1080x1920, a single still frame from a split-screen styling reel. Locked tripod, camera at hip height (1.05 m), perfectly level and frontal, 26mm-equivalent lens, deep focus, both full bodies sharp from head to toe, nothing cropped. Clean, calm beige monochrome look, true-to-life skin texture, no beauty filter.

Background: Minimal architectural interior matching the background of @image1: the back wall is a seamless warm greige limestone-textured plaster surface with soft cloudy mottling and very fine pores, matte finish; no artwork, no outlets, no windows, no curtains, no furniture. At the far left edge (0–6% of frame width) a perpendicular side wall in the same stone forms a clean inside corner, marked by a thin vertical recessed shadow line. The wall meets the floor along a crisp straight horizontal line at 77% of frame height, with a slim recessed shadow gap and no baseboard. Floor: large-format square light beige-grey stone tiles (about 60 cm) with soft cloudy veining, matte-honed finish and hairline grout lines receding in gentle perspective. Lighting: soft, even, diffused frontal daylight as if from a large overcast window behind the camera, about 5200K neutral-warm, very low contrast, no hard shadows, only soft contact shadows under each foot and faint soft shading in the left corner.

Model: @image1 is the model and background reference: match the woman's identity (face, hair, skin tone, body proportions) and the room from @image1; do NOT copy its clothing, shoes or poses. The same woman appears twice side by side (identical twin composite), exactly matching @image1: East Asian woman in her mid-20s, tall and slender with long legs and narrow shoulders, about 168 cm; fair, clear porcelain skin with a soft natural glow; long dark-brown hair falling past the chest in soft loose waves with a centre part and face-framing front strands; soft natural straight brows, gentle almond eyes, small nose, soft rosy-pink lips; minimal natural makeup; small silver hoop earrings and a delicate thin gold pendant necklace; natural short nails. Both faces, hair and bodies are identical to each other.

Layout: LEFT figure centred at 25% of frame width, RIGHT figure centred at 75%; both stand on the tile floor about 0.6 m in front of the wall with feet at 88% of frame height and the top of the head at 30% of frame height, same scale, about 1.2 m apart, bodies facing camera. The top 25% of the frame is clean empty wall, reserved for text added later in editing.

LEFT figure (WEARING) wears: oversized white heavyweight cotton crew-neck T-shirt with dropped shoulders, hip length, untucked and loose; over it an unbuttoned oversized light-grey fine-pinstripe cotton button-down shirt, sleeves loosely pushed below the elbows, hem at upper thigh, open front hanging straight; black ribbed-knit midi pencil skirt, mid-calf length, high elastic waistband, side slit on the right thigh; minimal white smooth-leather low-top sneakers; small ivory smooth-leather dome bag on a thin strap worn crossbody from left shoulder to right hip; black-lens thin-metal-frame sunglasses on her face. Pose: standing neutral, hands down beside the bag, looking at camera.

RIGHT figure (STYLING) wears: fitted white cotton baby tee with short cap sleeves, waist length, neatly tucked into a black ribbed-knit midi pencil skirt, mid-calf length, high waistband smooth and unfolded, its slit sitting at her right side seam so it is not visible from the front; barefoot; no sunglasses, no bag, no outer layer. Pose: standing straight and symmetrical, feet hip-width apart, arms relaxed at her sides, looking at camera. Clean minimal silhouette with a defined waist.

Physics and anatomy: each body's weight sits over its supporting foot with a believable centre of mass; feet make solid contact with the tiles and cast soft contact shadows; garments hang under real gravity with true fabric weight (crisp light cotton shirting, soft cotton jersey tees, heavy ribbed knit skirt that hugs the hips and drapes straight, soft fine-gauge knit cardigan); folds and tension follow the pose and fabric never clips through skin; hands have five correctly jointed fingers with visible contact and grip on anything they hold; long hair falls naturally with gravity over the shoulders.

Avoid: any text, letters, captions, logos, brand marks or watermark; curtains, artwork, outlets or furniture; extra people; the two figures looking different from each other; clothing or shoes from @image1; warped hands, extra fingers, distorted or missing limbs or feet, floating objects, clothing clipping, plastic skin, oversaturation, blur.
```

### K3.5 — 허리 접고 허리밴드 잡기 (C3 점프컷용 추가 키프레임)
레퍼런스: @image1 = model_reference.webp, @image2 = K1
```
@image2 is the master keyframe K1: keep the background, lighting, camera framing, scale and floor positions, the LEFT figure's outfit and both faces exactly as in @image2; change only the poses and the RIGHT figure's outfit as described below.

Photorealistic vertical 9:16 full-body fashion photograph, 1080x1920, a single still frame from a split-screen styling reel. Locked tripod, camera at hip height (1.05 m), perfectly level and frontal, 26mm-equivalent lens, deep focus, both full bodies sharp from head to toe, nothing cropped. Clean, calm beige monochrome look, true-to-life skin texture, no beauty filter.

Background: Minimal architectural interior matching the background of @image1: the back wall is a seamless warm greige limestone-textured plaster surface with soft cloudy mottling and very fine pores, matte finish; no artwork, no outlets, no windows, no curtains, no furniture. At the far left edge (0–6% of frame width) a perpendicular side wall in the same stone forms a clean inside corner, marked by a thin vertical recessed shadow line. The wall meets the floor along a crisp straight horizontal line at 77% of frame height, with a slim recessed shadow gap and no baseboard. Floor: large-format square light beige-grey stone tiles (about 60 cm) with soft cloudy veining, matte-honed finish and hairline grout lines receding in gentle perspective. Lighting: soft, even, diffused frontal daylight as if from a large overcast window behind the camera, about 5200K neutral-warm, very low contrast, no hard shadows, only soft contact shadows under each foot and faint soft shading in the left corner.

Model: @image1 is the model and background reference: match the woman's identity (face, hair, skin tone, body proportions) and the room from @image1; do NOT copy its clothing, shoes or poses. The same woman appears twice side by side (identical twin composite), exactly matching @image1: East Asian woman in her mid-20s, tall and slender with long legs and narrow shoulders, about 168 cm; fair, clear porcelain skin with a soft natural glow; long dark-brown hair falling past the chest in soft loose waves with a centre part and face-framing front strands; soft natural straight brows, gentle almond eyes, small nose, soft rosy-pink lips; minimal natural makeup; small silver hoop earrings and a delicate thin gold pendant necklace; natural short nails. Both faces, hair and bodies are identical to each other.

Layout: LEFT figure centred at 25% of frame width, RIGHT figure centred at 75%; both stand on the tile floor about 0.6 m in front of the wall with feet at 88% of frame height and the top of the head at 30% of frame height, same scale, about 1.2 m apart, bodies facing camera. The top 25% of the frame is clean empty wall, reserved for text added later in editing.

LEFT figure (WEARING) wears: oversized white heavyweight cotton crew-neck T-shirt with dropped shoulders, hip length, untucked and loose; over it an unbuttoned oversized light-grey fine-pinstripe cotton button-down shirt, sleeves loosely pushed below the elbows, hem at upper thigh, open front hanging straight; black ribbed-knit midi pencil skirt, mid-calf length, high elastic waistband, side slit on the right thigh; minimal white smooth-leather low-top sneakers; small ivory smooth-leather dome bag on a thin strap worn crossbody from left shoulder to right hip; black-lens thin-metal-frame sunglasses on her face. Pose: head tilting down toward her bag, long wavy hair starting to fall forward over one shoulder, both hands touching the bag.

RIGHT figure (STYLING) wears: fitted white cotton baby tee with short cap sleeves, waist length, neatly tucked into the same black ribbed-knit midi pencil skirt with the waistband folded over once into a neat 4 cm band at the natural waist; its slit still sits at her right side seam, so no slit is visible from the front; barefoot; no sunglasses, no bag, no outer layer. Pose: standing square to the camera, feet hip-width apart, both hands gripping the folded waistband at her hips (thumbs inside the band, fingers outside), elbows slightly out, chin slightly down, looking at her waistband.

Physics and anatomy: each body's weight sits over its supporting foot with a believable centre of mass; feet make solid contact with the tiles and cast soft contact shadows; garments hang under real gravity with true fabric weight (crisp light cotton shirting, soft cotton jersey tees, heavy ribbed knit skirt that hugs the hips and drapes straight, soft fine-gauge knit cardigan); folds and tension follow the pose and fabric never clips through skin; hands have five correctly jointed fingers with visible contact and grip on anything they hold; long hair falls naturally with gravity over the shoulders.

Avoid: any text, letters, captions, logos, brand marks or watermark; curtains, artwork, outlets or furniture; extra people; the two figures looking different from each other; clothing or shoes from @image1; warped hands, extra fingers, distorted or missing limbs or feet, floating objects, clothing clipping, plastic skin, oversaturation, blur.
```

### K4a — K3.5와 동일, 트임만 정면 (C3 점프컷용 추가 키프레임)
레퍼런스: @image1 = model_reference.webp, @image2 = **K3.5** (K1 아님)
```
@image2 is keyframe K3.5. Reproduce @image2 exactly — same background, lighting, framing, both women, both poses, hands, hair, the LEFT figure's entire outfit and the RIGHT figure's tee — and change ONE thing only: the RIGHT figure's black skirt has been rotated around her waist so its slit now sits exactly at centre-front, opening from the hem to mid-thigh with a narrow vertical gap showing a sliver of both knees. The folded 4 cm waistband band, skirt length and fit stay identical. Her body still faces the camera square on.

Photorealistic vertical 9:16 full-body fashion photograph, 1080x1920, a single still frame from a split-screen styling reel. Locked tripod, camera at hip height (1.05 m), perfectly level and frontal, 26mm-equivalent lens, deep focus, both full bodies sharp from head to toe, nothing cropped. Clean, calm beige monochrome look, true-to-life skin texture, no beauty filter.

Background: Minimal architectural interior matching the background of @image1: the back wall is a seamless warm greige limestone-textured plaster surface with soft cloudy mottling and very fine pores, matte finish; no artwork, no outlets, no windows, no curtains, no furniture. At the far left edge (0–6% of frame width) a perpendicular side wall in the same stone forms a clean inside corner, marked by a thin vertical recessed shadow line. The wall meets the floor along a crisp straight horizontal line at 77% of frame height, with a slim recessed shadow gap and no baseboard. Floor: large-format square light beige-grey stone tiles (about 60 cm) with soft cloudy veining, matte-honed finish and hairline grout lines receding in gentle perspective. Lighting: soft, even, diffused frontal daylight as if from a large overcast window behind the camera, about 5200K neutral-warm, very low contrast, no hard shadows, only soft contact shadows under each foot and faint soft shading in the left corner.

Model: @image1 is the model and background reference: match the woman's identity (face, hair, skin tone, body proportions) and the room from @image1; do NOT copy its clothing, shoes or poses. The same woman appears twice side by side (identical twin composite), exactly matching @image1: East Asian woman in her mid-20s, tall and slender with long legs and narrow shoulders, about 168 cm; fair, clear porcelain skin with a soft natural glow; long dark-brown hair falling past the chest in soft loose waves with a centre part and face-framing front strands; soft natural straight brows, gentle almond eyes, small nose, soft rosy-pink lips; minimal natural makeup; small silver hoop earrings and a delicate thin gold pendant necklace; natural short nails. Both faces, hair and bodies are identical to each other.

Layout: LEFT figure centred at 25% of frame width, RIGHT figure centred at 75%; both stand on the tile floor about 0.6 m in front of the wall with feet at 88% of frame height and the top of the head at 30% of frame height, same scale, about 1.2 m apart, bodies facing camera. The top 25% of the frame is clean empty wall, reserved for text added later in editing.

LEFT figure (WEARING) wears: oversized white heavyweight cotton crew-neck T-shirt with dropped shoulders, hip length, untucked and loose; over it an unbuttoned oversized light-grey fine-pinstripe cotton button-down shirt, sleeves loosely pushed below the elbows, hem at upper thigh, open front hanging straight; black ribbed-knit midi pencil skirt, mid-calf length, high elastic waistband, side slit on the right thigh; minimal white smooth-leather low-top sneakers; small ivory smooth-leather dome bag on a thin strap worn crossbody from left shoulder to right hip; black-lens thin-metal-frame sunglasses on her face. Pose: head tilting down toward her bag, long wavy hair starting to fall forward over one shoulder, both hands touching the bag.

RIGHT figure (STYLING) wears: fitted white cotton baby tee with short cap sleeves, waist length, neatly tucked into the same black ribbed-knit midi pencil skirt with the waistband folded over once into a neat 4 cm band and the skirt rotated so the slit sits exactly centre-front, opening from the hem to mid-thigh; barefoot; no sunglasses, no bag, no outer layer. Pose: standing square to the camera, feet hip-width apart, both hands gripping the folded waistband at her hips (thumbs inside the band, fingers outside), elbows slightly out, chin slightly down, looking at her waistband.

Physics and anatomy: each body's weight sits over its supporting foot with a believable centre of mass; feet make solid contact with the tiles and cast soft contact shadows; garments hang under real gravity with true fabric weight (crisp light cotton shirting, soft cotton jersey tees, heavy ribbed knit skirt that hugs the hips and drapes straight, soft fine-gauge knit cardigan); folds and tension follow the pose and fabric never clips through skin; hands have five correctly jointed fingers with visible contact and grip on anything they hold; long hair falls naturally with gravity over the shoulders.

Avoid: any text, letters, captions, logos, brand marks or watermark; curtains, artwork, outlets or furniture; extra people; the two figures looking different from each other; clothing or shoes from @image1; warped hands, extra fingers, distorted or missing limbs or feet, floating objects, clothing clipping, plastic skin, oversaturation, blur.
```

### K4 — 6.5s 스커트 트임
```
@image2 is the master keyframe K1: keep the background, lighting, camera framing, scale and floor positions, the LEFT figure's outfit and both faces exactly as in @image2; change only the poses and the RIGHT figure's outfit as described below.

Photorealistic vertical 9:16 full-body fashion photograph, 1080x1920, a single still frame from a split-screen styling reel. Locked tripod, camera at hip height (1.05 m), perfectly level and frontal, 26mm-equivalent lens, deep focus, both full bodies sharp from head to toe, nothing cropped. Clean, calm beige monochrome look, true-to-life skin texture, no beauty filter.

Background: Minimal architectural interior matching the background of @image1: the back wall is a seamless warm greige limestone-textured plaster surface with soft cloudy mottling and very fine pores, matte finish; no artwork, no outlets, no windows, no curtains, no furniture. At the far left edge (0–6% of frame width) a perpendicular side wall in the same stone forms a clean inside corner, marked by a thin vertical recessed shadow line. The wall meets the floor along a crisp straight horizontal line at 77% of frame height, with a slim recessed shadow gap and no baseboard. Floor: large-format square light beige-grey stone tiles (about 60 cm) with soft cloudy veining, matte-honed finish and hairline grout lines receding in gentle perspective. Lighting: soft, even, diffused frontal daylight as if from a large overcast window behind the camera, about 5200K neutral-warm, very low contrast, no hard shadows, only soft contact shadows under each foot and faint soft shading in the left corner.

Model: @image1 is the model and background reference: match the woman's identity (face, hair, skin tone, body proportions) and the room from @image1; do NOT copy its clothing, shoes or poses. The same woman appears twice side by side (identical twin composite), exactly matching @image1: East Asian woman in her mid-20s, tall and slender with long legs and narrow shoulders, about 168 cm; fair, clear porcelain skin with a soft natural glow; long dark-brown hair falling past the chest in soft loose waves with a centre part and face-framing front strands; soft natural straight brows, gentle almond eyes, small nose, soft rosy-pink lips; minimal natural makeup; small silver hoop earrings and a delicate thin gold pendant necklace; natural short nails. Both faces, hair and bodies are identical to each other.

Layout: LEFT figure centred at 25% of frame width, RIGHT figure centred at 75%; both stand on the tile floor about 0.6 m in front of the wall with feet at 88% of frame height and the top of the head at 30% of frame height, same scale, about 1.2 m apart, bodies facing camera. The top 25% of the frame is clean empty wall, reserved for text added later in editing.

LEFT figure (WEARING) wears: oversized white heavyweight cotton crew-neck T-shirt with dropped shoulders, hip length, untucked and loose; over it an unbuttoned oversized light-grey fine-pinstripe cotton button-down shirt, sleeves loosely pushed below the elbows, hem at upper thigh, open front hanging straight; black ribbed-knit midi pencil skirt, mid-calf length, high elastic waistband, side slit on the right thigh; minimal white smooth-leather low-top sneakers; small ivory smooth-leather dome bag on a thin strap worn crossbody from left shoulder to right hip; black-lens thin-metal-frame sunglasses on her face. Pose: head tilted down looking at her bag, long wavy hair falling forward over one shoulder and partly across her sunglasses, both hands touching the bag.

RIGHT figure (STYLING) wears: fitted white cotton baby tee with short cap sleeves, waist length, neatly tucked into the same black ribbed-knit midi pencil skirt with the waistband folded over once into a neat 4 cm band and the skirt rotated so the slit sits exactly centre-front, opening from the hem to mid-thigh; barefoot; no sunglasses, no bag, no outer layer. Pose: both hands on her hips with elbows out, weight even, chin up, confident expression; a narrow vertical gap at the front slit shows a sliver of both knees; tee smooth and tucked.

Physics and anatomy: each body's weight sits over its supporting foot with a believable centre of mass; feet make solid contact with the tiles and cast soft contact shadows; garments hang under real gravity with true fabric weight (crisp light cotton shirting, soft cotton jersey tees, heavy ribbed knit skirt that hugs the hips and drapes straight, soft fine-gauge knit cardigan); folds and tension follow the pose and fabric never clips through skin; hands have five correctly jointed fingers with visible contact and grip on anything they hold; long hair falls naturally with gravity over the shoulders.

Avoid: any text, letters, captions, logos, brand marks or watermark; curtains, artwork, outlets or furniture; extra people; the two figures looking different from each other; clothing or shoes from @image1; warped hands, extra fingers, distorted or missing limbs or feet, floating objects, clothing clipping, plastic skin, oversaturation, blur.
```

### K5 — 8.5s 크롭 가디건
```
@image2 is the master keyframe K1: keep the background, lighting, camera framing, scale and floor positions, the LEFT figure's outfit and both faces exactly as in @image2; change only the poses and the RIGHT figure's outfit as described below.

Photorealistic vertical 9:16 full-body fashion photograph, 1080x1920, a single still frame from a split-screen styling reel. Locked tripod, camera at hip height (1.05 m), perfectly level and frontal, 26mm-equivalent lens, deep focus, both full bodies sharp from head to toe, nothing cropped. Clean, calm beige monochrome look, true-to-life skin texture, no beauty filter.

Background: Minimal architectural interior matching the background of @image1: the back wall is a seamless warm greige limestone-textured plaster surface with soft cloudy mottling and very fine pores, matte finish; no artwork, no outlets, no windows, no curtains, no furniture. At the far left edge (0–6% of frame width) a perpendicular side wall in the same stone forms a clean inside corner, marked by a thin vertical recessed shadow line. The wall meets the floor along a crisp straight horizontal line at 77% of frame height, with a slim recessed shadow gap and no baseboard. Floor: large-format square light beige-grey stone tiles (about 60 cm) with soft cloudy veining, matte-honed finish and hairline grout lines receding in gentle perspective. Lighting: soft, even, diffused frontal daylight as if from a large overcast window behind the camera, about 5200K neutral-warm, very low contrast, no hard shadows, only soft contact shadows under each foot and faint soft shading in the left corner.

Model: @image1 is the model and background reference: match the woman's identity (face, hair, skin tone, body proportions) and the room from @image1; do NOT copy its clothing, shoes or poses. The same woman appears twice side by side (identical twin composite), exactly matching @image1: East Asian woman in her mid-20s, tall and slender with long legs and narrow shoulders, about 168 cm; fair, clear porcelain skin with a soft natural glow; long dark-brown hair falling past the chest in soft loose waves with a centre part and face-framing front strands; soft natural straight brows, gentle almond eyes, small nose, soft rosy-pink lips; minimal natural makeup; small silver hoop earrings and a delicate thin gold pendant necklace; natural short nails. Both faces, hair and bodies are identical to each other.

Layout: LEFT figure centred at 25% of frame width, RIGHT figure centred at 75%; both stand on the tile floor about 0.6 m in front of the wall with feet at 88% of frame height and the top of the head at 30% of frame height, same scale, about 1.2 m apart, bodies facing camera. The top 25% of the frame is clean empty wall, reserved for text added later in editing.

LEFT figure (WEARING) wears: oversized white heavyweight cotton crew-neck T-shirt with dropped shoulders, hip length, untucked and loose; over it an unbuttoned oversized light-grey fine-pinstripe cotton button-down shirt, sleeves loosely pushed below the elbows, hem at upper thigh, open front hanging straight; black ribbed-knit midi pencil skirt, mid-calf length, high elastic waistband, side slit on the right thigh; minimal white smooth-leather low-top sneakers; small ivory smooth-leather dome bag on a thin strap worn crossbody from left shoulder to right hip; black-lens thin-metal-frame sunglasses on her face. Pose: left hand on her hip, chin lifted, slight pout at camera.

RIGHT figure (STYLING) wears: light-grey cropped crew-neck fine-knit cardigan with six small buttons all fastened, hem ending exactly at the folded waistband so no tee shows at the waist, sleeves to the wrist, the white tee neckline just visible at the collar; under it a fitted white cotton baby tee with short cap sleeves, waist length, neatly tucked in; the same black ribbed-knit midi pencil skirt with the waistband folded over once into a neat 4 cm band and the skirt rotated so the slit sits exactly centre-front, opening from the hem to mid-thigh; slim black smartwatch on the left wrist; barefoot; no sunglasses, no bag. Pose: standing straight, right hand adjusting the left cardigan cuff at the wrist so the watch shows, looking at camera.

Physics and anatomy: each body's weight sits over its supporting foot with a believable centre of mass; feet make solid contact with the tiles and cast soft contact shadows; garments hang under real gravity with true fabric weight (crisp light cotton shirting, soft cotton jersey tees, heavy ribbed knit skirt that hugs the hips and drapes straight, soft fine-gauge knit cardigan); folds and tension follow the pose and fabric never clips through skin; hands have five correctly jointed fingers with visible contact and grip on anything they hold; long hair falls naturally with gravity over the shoulders.

Avoid: any text, letters, captions, logos, brand marks or watermark; curtains, artwork, outlets or furniture; extra people; the two figures looking different from each other; clothing or shoes from @image1; warped hands, extra fingers, distorted or missing limbs or feet, floating objects, clothing clipping, plastic skin, oversaturation, blur.
```

### K6 — 11.0s 스니커즈 + 머리 묶기
```
@image2 is the master keyframe K1: keep the background, lighting, camera framing, scale and floor positions, the LEFT figure's outfit and both faces exactly as in @image2; change only the poses and the RIGHT figure's outfit as described below.

Photorealistic vertical 9:16 full-body fashion photograph, 1080x1920, a single still frame from a split-screen styling reel. Locked tripod, camera at hip height (1.05 m), perfectly level and frontal, 26mm-equivalent lens, deep focus, both full bodies sharp from head to toe, nothing cropped. Clean, calm beige monochrome look, true-to-life skin texture, no beauty filter.

Background: Minimal architectural interior matching the background of @image1: the back wall is a seamless warm greige limestone-textured plaster surface with soft cloudy mottling and very fine pores, matte finish; no artwork, no outlets, no windows, no curtains, no furniture. At the far left edge (0–6% of frame width) a perpendicular side wall in the same stone forms a clean inside corner, marked by a thin vertical recessed shadow line. The wall meets the floor along a crisp straight horizontal line at 77% of frame height, with a slim recessed shadow gap and no baseboard. Floor: large-format square light beige-grey stone tiles (about 60 cm) with soft cloudy veining, matte-honed finish and hairline grout lines receding in gentle perspective. Lighting: soft, even, diffused frontal daylight as if from a large overcast window behind the camera, about 5200K neutral-warm, very low contrast, no hard shadows, only soft contact shadows under each foot and faint soft shading in the left corner.

Model: @image1 is the model and background reference: match the woman's identity (face, hair, skin tone, body proportions) and the room from @image1; do NOT copy its clothing, shoes or poses. The same woman appears twice side by side (identical twin composite), exactly matching @image1: East Asian woman in her mid-20s, tall and slender with long legs and narrow shoulders, about 168 cm; fair, clear porcelain skin with a soft natural glow; long dark-brown hair falling past the chest in soft loose waves with a centre part and face-framing front strands; soft natural straight brows, gentle almond eyes, small nose, soft rosy-pink lips; minimal natural makeup; small silver hoop earrings and a delicate thin gold pendant necklace; natural short nails. Both faces, hair and bodies are identical to each other.

Layout: LEFT figure centred at 25% of frame width, RIGHT figure centred at 75%; both stand on the tile floor about 0.6 m in front of the wall with feet at 88% of frame height and the top of the head at 30% of frame height, same scale, about 1.2 m apart, bodies facing camera. The top 25% of the frame is clean empty wall, reserved for text added later in editing.

LEFT figure (WEARING) wears: oversized white heavyweight cotton crew-neck T-shirt with dropped shoulders, hip length, untucked and loose; over it an unbuttoned oversized light-grey fine-pinstripe cotton button-down shirt, sleeves loosely pushed below the elbows, hem at upper thigh, open front hanging straight; black ribbed-knit midi pencil skirt, mid-calf length, high elastic waistband, side slit on the right thigh; minimal white smooth-leather low-top sneakers; small ivory smooth-leather dome bag on a thin strap worn crossbody from left shoulder to right hip; black-lens thin-metal-frame sunglasses on her face. Pose: right hand adjusting the shirt collar, looking slightly to her left.

RIGHT figure (STYLING) wears: light-grey cropped crew-neck fine-knit cardigan with six small buttons all fastened, hem ending exactly at the folded waistband so no tee shows at the waist, sleeves to the wrist, the white tee neckline just visible at the collar; under it a fitted white cotton baby tee with short cap sleeves, waist length, neatly tucked in; the same black ribbed-knit midi pencil skirt with the waistband folded over once into a neat 4 cm band and the skirt rotated so the slit sits exactly centre-front, opening from the hem to mid-thigh; slim black smartwatch on the left wrist; retro white-and-silver chunky running sneakers with grey suede overlays, laces tied, both feet flat on the floor. She is tying her hair up: both hands raised behind her head, left hand holding all of her long wavy hair gathered at mid-height on the back of her head, right hand looping a thin black hair tie around it, elbows out to the sides, chin slightly down, eyes to camera; a few loose strands at the temples; the LEFT figure keeps her hair down loose. No hat, no sunglasses, no bag yet.

Physics and anatomy: each body's weight sits over its supporting foot with a believable centre of mass; feet make solid contact with the tiles and cast soft contact shadows; garments hang under real gravity with true fabric weight (crisp light cotton shirting, soft cotton jersey tees, heavy ribbed knit skirt that hugs the hips and drapes straight, soft fine-gauge knit cardigan); folds and tension follow the pose and fabric never clips through skin; hands have five correctly jointed fingers with visible contact and grip on anything they hold; long hair falls naturally with gravity over the shoulders.

Avoid: any text, letters, captions, logos, brand marks or watermark; curtains, artwork, outlets or furniture; extra people; the two figures looking different from each other; clothing or shoes from @image1; warped hands, extra fingers, distorted or missing limbs or feet, floating objects, clothing clipping, plastic skin, oversaturation, blur.
```

### K7 — 14.0s 최종
```
@image2 is the master keyframe K1: keep the background, lighting, camera framing, scale and floor positions, the LEFT figure's outfit and both faces exactly as in @image2; change only the poses and the RIGHT figure's outfit as described below.

Photorealistic vertical 9:16 full-body fashion photograph, 1080x1920, a single still frame from a split-screen styling reel. Locked tripod, camera at hip height (1.05 m), perfectly level and frontal, 26mm-equivalent lens, deep focus, both full bodies sharp from head to toe, nothing cropped. Clean, calm beige monochrome look, true-to-life skin texture, no beauty filter.

Background: Minimal architectural interior matching the background of @image1: the back wall is a seamless warm greige limestone-textured plaster surface with soft cloudy mottling and very fine pores, matte finish; no artwork, no outlets, no windows, no curtains, no furniture. At the far left edge (0–6% of frame width) a perpendicular side wall in the same stone forms a clean inside corner, marked by a thin vertical recessed shadow line. The wall meets the floor along a crisp straight horizontal line at 77% of frame height, with a slim recessed shadow gap and no baseboard. Floor: large-format square light beige-grey stone tiles (about 60 cm) with soft cloudy veining, matte-honed finish and hairline grout lines receding in gentle perspective. Lighting: soft, even, diffused frontal daylight as if from a large overcast window behind the camera, about 5200K neutral-warm, very low contrast, no hard shadows, only soft contact shadows under each foot and faint soft shading in the left corner.

Model: @image1 is the model and background reference: match the woman's identity (face, hair, skin tone, body proportions) and the room from @image1; do NOT copy its clothing, shoes or poses. The same woman appears twice side by side (identical twin composite), exactly matching @image1: East Asian woman in her mid-20s, tall and slender with long legs and narrow shoulders, about 168 cm; fair, clear porcelain skin with a soft natural glow; long dark-brown hair falling past the chest in soft loose waves with a centre part and face-framing front strands; soft natural straight brows, gentle almond eyes, small nose, soft rosy-pink lips; minimal natural makeup; small silver hoop earrings and a delicate thin gold pendant necklace; natural short nails. Both faces, hair and bodies are identical to each other.

Layout: LEFT figure centred at 25% of frame width, RIGHT figure centred at 75%; both stand on the tile floor about 0.6 m in front of the wall with feet at 88% of frame height and the top of the head at 30% of frame height, same scale, about 1.2 m apart, bodies facing camera. The top 25% of the frame is clean empty wall, reserved for text added later in editing.

LEFT figure (WEARING) wears: oversized white heavyweight cotton crew-neck T-shirt with dropped shoulders, hip length, untucked and loose; over it an unbuttoned oversized light-grey fine-pinstripe cotton button-down shirt, sleeves loosely pushed below the elbows, hem at upper thigh, open front hanging straight; black ribbed-knit midi pencil skirt, mid-calf length, high elastic waistband, side slit on the right thigh; minimal white smooth-leather low-top sneakers; small ivory smooth-leather dome bag on a thin strap worn crossbody from left shoulder to right hip; black-lens thin-metal-frame sunglasses on her face. Pose: standing square to the camera, shoulders, hips, toes and face fully frontal, weight even on both feet, right hand lightly touching the side of her neck, left arm relaxed by her side, chin level, looking straight into the lens with a soft relaxed expression.

RIGHT figure (STYLING) wears the full styled look: hair tied up in a sleek mid-height ponytail with a thin black hair tie, smooth pulled-back crown, the long wavy length falling down between her shoulder blades, two soft face-framing strands at the temples, ears and silver hoops visible (only the RIGHT figure; the LEFT figure keeps her hair down loose); no hat; black sunglasses; light-grey cropped crew-neck fine-knit cardigan with six small buttons all fastened, hem ending exactly at the folded waistband so no tee shows at the waist, sleeves to the wrist, the white tee neckline just visible at the collar; under it a fitted white cotton baby tee with short cap sleeves, waist length, neatly tucked in; the same black ribbed-knit midi pencil skirt with the waistband folded over once into a neat 4 cm band and the skirt rotated so the slit sits exactly centre-front, opening from the hem to mid-thigh; retro white-and-silver chunky running sneakers with grey suede overlays, laces tied; slim black smartwatch on the left wrist; carrying a black woven-leather east-west tote bag with two short handles. Pose: weight on her right leg, left knee bent and pushed forward so the lower thigh and knee show through the front slit with the skirt panels parting naturally; her left hand holds the tote by both handles, hanging low in front of her left shin; right hand resting on her right upper thigh; shoulders, hips and face stay square to the camera, chin level, looking straight into the lens with a cool, confident expression. Both women face the camera head-on; neither turns her head or body.

Physics and anatomy: each body's weight sits over its supporting foot with a believable centre of mass; feet make solid contact with the tiles and cast soft contact shadows; garments hang under real gravity with true fabric weight (crisp light cotton shirting, soft cotton jersey tees, heavy ribbed knit skirt that hugs the hips and drapes straight, soft fine-gauge knit cardigan); folds and tension follow the pose and fabric never clips through skin; hands have five correctly jointed fingers with visible contact and grip on anything they hold; long hair falls naturally with gravity over the shoulders.

Avoid: any text, letters, captions, logos, brand marks or watermark; curtains, artwork, outlets or furniture; extra people; the two figures looking different from each other; clothing or shoes from @image1; warped hands, extra fingers, distorted or missing limbs or feet, floating objects, clothing clipping, plastic skin, oversaturation, blur.
```

---

## 4. 영상 프롬프트 — Wan 3.0 레퍼런스 모드

### 4-0. Wan 3.0 설정
- 모드: **Reference-to-Video**. 키프레임을 `@image` 레퍼런스로 넣고, 프롬프트에서 시작·끝 장면을 지시합니다.
- **업로드 순서 = @image 번호**. 레퍼런스는 키프레임만 넣습니다(모델·배경은 키프레임에 이미 들어 있음).
- 비율 **9:16**, 길이는 각 프롬프트에 적힌 초수. 배속 조정 필요 없음.
- 네거티브 입력란이 없어서 금지 항목은 프롬프트 안 `Avoid:` 문단에 있습니다.
- **프롬프트 자동 보강(Prompt enhancement / extend)은 끄세요.**

### 4-B. 클립 생성 (키프레임 2장씩 · 6클립) — 메인
**모든 클립 공통: @image1 = 시작 키프레임, @image2 = 끝 키프레임.** 이 두 장만 올립니다.

**C1: @image1 = K1, @image2 = K2 · 길이 3초 (원본 0–2.5s)**
```
Vertical 9:16 split-screen fashion reel, 1080x1920, 30fps, photorealistic. One continuous locked-off tripod shot: absolutely no camera movement, no zoom, no pan, no handheld shake, no cut to close-up. Camera at hip height (1.05 m), perfectly level and frontal, 26mm-equivalent lens, deep focus, both full bodies sharp from head to toe at all times, nothing cropped. Clean, calm beige monochrome look, realistic smartphone-creator footage, true-to-life skin texture, no beauty filter.

References: @image1 = opening frame (keyframe K1). @image2 = closing frame (keyframe K2). The shot opens on exactly the composition, outfits and poses of @image1 and finishes on exactly the composition, outfits and poses of @image2, as one continuous shot. Duration 3 seconds.

Background: The room is exactly as in the reference images: the back wall is a seamless warm greige limestone-textured plaster surface with soft cloudy mottling and very fine pores, matte finish; no artwork, no outlets, no windows, no curtains, no furniture. At the far left edge (0–6% of frame width) a perpendicular side wall in the same stone forms a clean inside corner, marked by a thin vertical recessed shadow line. The wall meets the floor along a crisp straight horizontal line at 77% of frame height, with a slim recessed shadow gap and no baseboard. Floor: large-format square light beige-grey stone tiles (about 60 cm) with soft cloudy veining, matte-honed finish and hairline grout lines receding in gentle perspective. Lighting: soft, even, diffused frontal daylight as if from a large overcast window behind the camera, about 5200K neutral-warm, very low contrast, no hard shadows, only soft contact shadows under each foot and faint soft shading in the left corner.

Model: Both figures are the same woman shown in @image1 and @image2; keep her face, hair, skin tone and body exactly as in those images. The same woman appears twice side by side (identical twin composite): East Asian woman in her mid-20s, tall and slender with long legs and narrow shoulders, about 168 cm; fair, clear porcelain skin with a soft natural glow; long dark-brown hair falling past the chest in soft loose waves with a centre part and face-framing front strands; soft natural straight brows, gentle almond eyes, small nose, soft rosy-pink lips; minimal natural makeup; small silver hoop earrings and a delicate thin gold pendant necklace; natural short nails. Both faces, hair and bodies are identical to each other and stay consistent in every frame; long hair moves with head turns and settles naturally.

Layout: LEFT figure centred at 25% of frame width, RIGHT figure centred at 75%; both stand on the tile floor about 0.6 m in front of the wall with feet at 88% of frame height and the top of the head at 30% of frame height, same scale, about 1.2 m apart, bodies facing camera. The top 25% of the frame is clean empty wall, reserved for text added later in editing. Both figures keep their floor positions for the whole shot.

LEFT figure (WEARING) wears, unchanged for the entire shot: oversized white heavyweight cotton crew-neck T-shirt with dropped shoulders, hip length, untucked and loose; over it an unbuttoned oversized light-grey fine-pinstripe cotton button-down shirt, sleeves loosely pushed below the elbows, hem at upper thigh, open front hanging straight; black ribbed-knit midi pencil skirt, mid-calf length, high elastic waistband, side slit on the right thigh; minimal white smooth-leather low-top sneakers; small ivory smooth-leather dome bag on a thin strap worn crossbody from left shoulder to right hip; black-lens thin-metal-frame sunglasses on her face. She never changes or removes any garment; she only makes small idle fidgets.

RIGHT figure (STYLING) at the start (as in @image1) wears: oversized white heavyweight cotton crew-neck T-shirt with dropped shoulders, hip length, untucked and loose; over it an unbuttoned oversized light-grey fine-pinstripe cotton button-down shirt, sleeves loosely pushed below the elbows, hem at upper thigh, open front hanging straight; black ribbed-knit midi pencil skirt, mid-calf length, high elastic waistband, side slit on the right thigh; minimal white smooth-leather low-top sneakers; small ivory smooth-leather dome bag on a thin strap worn crossbody from left shoulder to right hip; holding the black-lens thin-metal-frame sunglasses in her right hand.

RIGHT figure (STYLING) at the end (as in @image2) wears: only the oversized white heavyweight cotton crew-neck T-shirt (hip length, untucked) over the black ribbed-knit midi pencil skirt with its slit on the right side; grey shirt, bag and sunglasses gone; right foot bare, a white leather low-top sneaker half pulled off her left heel.

Only the RIGHT figure changes clothes. Garment changes that are not physically shown happen as crisp 2–3 frame snap cuts on the RIGHT figure only, with slight motion blur; the background, lighting and LEFT figure continue uninterrupted. Once a garment is set, its shape, colour, button count and slit position stay constant.

Action: RIGHT figure: pulls her sunglasses off and drops them to the floor at her right; lifts the crossbody bag strap over her head and lets the bag fall straight down; rolls the grey shirt back off both shoulders, the light cotton billowing behind her, and tosses it down to her left where it crumples on the carpet; kicks off her right sneaker, then lifts her left knee and pulls the left sneaker off with her right hand, balancing on the bare right foot. LEFT figure: runs fingers through her hair, tucks it behind her right ear, then lowers both hands to the bag.

Physics: physically accurate motion and cloth simulation with real gravity and inertia. The light cotton shirt billows and settles in about 0.6 s and falls in an arc when tossed; jersey tees move softly; the heavy ribbed knit skirt swings slowly with slight lag behind the hips and parts naturally at the slit; the fine-knit cardigan drapes softly; dropped shoes and bags fall straight down and bounce once on the stone tiles; removed items leave the frame and never reappear. Feet stay planted on the tiles with soft contact shadows unless deliberately lifted; no sliding or floating. Weight shifts follow the centre of mass over the supporting foot. Hands have five correctly jointed fingers and visibly grip the garments they handle; fabric never clips through the body.

Avoid: camera movement, zoom, cuts to close-up, any text, captions, subtitles, logos, brand marks or watermark, curtains, artwork, outlets or furniture, extra people, merged figures, the two figures looking different from each other, outfit swapping between left and right, clothing or shoes from the reference image, warped hands, extra fingers, floating objects, clothing clipping, melting or morphing fabric, distorted legs, missing feet, plastic skin, oversaturation, blur, low resolution.
```

**C2: @image1 = K2, @image2 = K3 · 길이 3초 (원본 2.5–5s)**
```
Vertical 9:16 split-screen fashion reel, 1080x1920, 30fps, photorealistic. One continuous locked-off tripod shot: absolutely no camera movement, no zoom, no pan, no handheld shake, no cut to close-up. Camera at hip height (1.05 m), perfectly level and frontal, 26mm-equivalent lens, deep focus, both full bodies sharp from head to toe at all times, nothing cropped. Clean, calm beige monochrome look, realistic smartphone-creator footage, true-to-life skin texture, no beauty filter.

References: @image1 = opening frame (keyframe K2). @image2 = closing frame (keyframe K3). The shot opens on exactly the composition, outfits and poses of @image1 and finishes on exactly the composition, outfits and poses of @image2, as one continuous shot. Duration 3 seconds.

Background: The room is exactly as in the reference images: the back wall is a seamless warm greige limestone-textured plaster surface with soft cloudy mottling and very fine pores, matte finish; no artwork, no outlets, no windows, no curtains, no furniture. At the far left edge (0–6% of frame width) a perpendicular side wall in the same stone forms a clean inside corner, marked by a thin vertical recessed shadow line. The wall meets the floor along a crisp straight horizontal line at 77% of frame height, with a slim recessed shadow gap and no baseboard. Floor: large-format square light beige-grey stone tiles (about 60 cm) with soft cloudy veining, matte-honed finish and hairline grout lines receding in gentle perspective. Lighting: soft, even, diffused frontal daylight as if from a large overcast window behind the camera, about 5200K neutral-warm, very low contrast, no hard shadows, only soft contact shadows under each foot and faint soft shading in the left corner.

Model: Both figures are the same woman shown in @image1 and @image2; keep her face, hair, skin tone and body exactly as in those images. The same woman appears twice side by side (identical twin composite): East Asian woman in her mid-20s, tall and slender with long legs and narrow shoulders, about 168 cm; fair, clear porcelain skin with a soft natural glow; long dark-brown hair falling past the chest in soft loose waves with a centre part and face-framing front strands; soft natural straight brows, gentle almond eyes, small nose, soft rosy-pink lips; minimal natural makeup; small silver hoop earrings and a delicate thin gold pendant necklace; natural short nails. Both faces, hair and bodies are identical to each other and stay consistent in every frame; long hair moves with head turns and settles naturally.

Layout: LEFT figure centred at 25% of frame width, RIGHT figure centred at 75%; both stand on the tile floor about 0.6 m in front of the wall with feet at 88% of frame height and the top of the head at 30% of frame height, same scale, about 1.2 m apart, bodies facing camera. The top 25% of the frame is clean empty wall, reserved for text added later in editing. Both figures keep their floor positions for the whole shot.

LEFT figure (WEARING) wears, unchanged for the entire shot: oversized white heavyweight cotton crew-neck T-shirt with dropped shoulders, hip length, untucked and loose; over it an unbuttoned oversized light-grey fine-pinstripe cotton button-down shirt, sleeves loosely pushed below the elbows, hem at upper thigh, open front hanging straight; black ribbed-knit midi pencil skirt, mid-calf length, high elastic waistband, side slit on the right thigh; minimal white smooth-leather low-top sneakers; small ivory smooth-leather dome bag on a thin strap worn crossbody from left shoulder to right hip; black-lens thin-metal-frame sunglasses on her face. She never changes or removes any garment; she only makes small idle fidgets.

RIGHT figure (STYLING) at the start (as in @image1) wears: only the oversized white heavyweight cotton crew-neck T-shirt (hip length, untucked) over the black ribbed-knit midi pencil skirt with its slit on the right side; grey shirt, bag and sunglasses gone; right foot bare, a white leather low-top sneaker half pulled off her left heel.

RIGHT figure (STYLING) at the end (as in @image2) wears: fitted white cotton baby tee with short cap sleeves, waist length, neatly tucked into a black ribbed-knit midi pencil skirt, mid-calf length, high waistband smooth and unfolded, its slit sitting at her right side seam so it is not visible from the front; barefoot; no sunglasses, no bag, no outer layer.

Only the RIGHT figure changes clothes. Garment changes that are not physically shown happen as crisp 2–3 frame snap cuts on the RIGHT figure only, with slight motion blur; the background, lighting and LEFT figure continue uninterrupted. Once a garment is set, its shape, colour, button count and slit position stay constant.

Action: RIGHT figure: sets her left foot down barefoot, then holds up a fitted white baby tee by its shoulders in front of her body for a beat; quick snap cut — the tee is on, she pulls the hem down with both hands, smooths the sides and tucks it into the skirt, then stands straight with arms at her sides. LEFT figure: smooths her shirt at the waist, flips her hair with her right hand, then returns to a neutral stance.

Physics: physically accurate motion and cloth simulation with real gravity and inertia. The light cotton shirt billows and settles in about 0.6 s and falls in an arc when tossed; jersey tees move softly; the heavy ribbed knit skirt swings slowly with slight lag behind the hips and parts naturally at the slit; the fine-knit cardigan drapes softly; dropped shoes and bags fall straight down and bounce once on the stone tiles; removed items leave the frame and never reappear. Feet stay planted on the tiles with soft contact shadows unless deliberately lifted; no sliding or floating. Weight shifts follow the centre of mass over the supporting foot. Hands have five correctly jointed fingers and visibly grip the garments they handle; fabric never clips through the body.

Avoid: camera movement, zoom, cuts to close-up, any text, captions, subtitles, logos, brand marks or watermark, curtains, artwork, outlets or furniture, extra people, merged figures, the two figures looking different from each other, outfit swapping between left and right, clothing or shoes from the reference image, warped hands, extra fingers, floating objects, clothing clipping, melting or morphing fabric, distorted legs, missing feet, plastic skin, oversaturation, blur, low resolution.
```

**C3: K3 → K4 (원본 5–6.5s) — 재설계: 스커트 회전은 생성하지 않고 편집으로 만든다**

> **왜 계속 안 되나:** 영상 모델은 옷을 몸 표면에 붙은 무늬처럼 다룹니다. 그래서 "옷만 몸을 기준으로 돌아가는" 동작은 프롬프트를 아무리 고쳐도 거의 안 나와요. 트임이 그 자리에 스르륵 생기거나, 몸이 같이 돌아갑니다. 원본 영상도 이 구간은 실제 회전 없이 **숨은 점프컷**(6.0초 → 6.5초)으로 처리했어요.
> 그래서 회전 자체를 생성시키지 않는 두 가지 방법으로 바꿨습니다.

#### 방법 1 (추천): 점프컷 분할 — 성공률 가장 높음
같은 포즈(양손으로 접은 허리밴드를 잡은 자세)에서 **트임 위치만 다른 키프레임 2장**을 만들고, 클립 2개를 그 지점에서 잘라 붙입니다. 포즈가 같아서 컷을 붙이면 순간적으로 휙 돌린 것처럼 보여요.

1. 이미지 2장 추가 생성 (3장의 **K3.5**, **K4a** 프롬프트)
   - K3.5: 허리 접고 양손으로 허리밴드 잡음, 트임은 아직 옆(안 보임)
   - K4a: K3.5와 완전히 같은데 트임만 정면 중앙 → K3.5를 @image2로 넣고 편집
2. 클립 2개 생성 (아래 C3a, C3b)
3. 편집: C3a 끝 → C3b 시작을 바로 붙이고, 이음새에 **2~3프레임 휩/스핀 블러 전환 + 휙(whoosh) 효과음**을 비트에 맞춰 넣기. 두 클립 합쳐 1.5~2초가 되도록 1.5배속 정도.

**C3a: @image1 = K3, @image2 = K3.5 · 길이 2초**
```
@image1 = opening frame (keyframe K3), @image2 = closing frame (keyframe K3.5). One continuous 2-second locked-off shot, vertical 9:16, no camera movement, no cuts. Keep the room, lighting, framing, both women's faces and every garment exactly as in @image1 and @image2.

RIGHT woman: she hooks both thumbs inside the front of her skirt waistband and rolls it down once, all the way around, into a neat 4 cm black fold band at her natural waist; then she keeps gripping the folded band at both hips (thumbs inside, fingers outside), elbows slightly out, looking down at her waist, ending exactly like @image2. The skirt does not rotate and no slit is visible from the front. Her body stays square to the camera and her bare feet stay planted.

LEFT woman: outfit unchanged (open grey pinstripe shirt over a white tee, black side-slit midi skirt, white sneakers, ivory crossbody bag, sunglasses). She slowly tilts her head down toward her bag, long wavy hair starting to fall forward over one shoulder, both hands touching the bag.

Physics: the ribbed knit stretches slightly as it rolls and springs back flat; the fold band sits even all the way around; fingers visibly grip the fabric; nothing clips through the body; soft contact shadows under the feet.

Avoid: a slit appearing, the skirt turning, the body or torso turning, camera movement, cuts, text, logos, extra people, warped hands, extra fingers.
```

**C3b: @image1 = K4a, @image2 = K4 · 길이 2초**
```
@image1 = opening frame (keyframe K4a), @image2 = closing frame (keyframe K4). One continuous 2-second locked-off shot, vertical 9:16, no camera movement, no cuts. Keep the room, lighting, framing, both women's faces and every garment exactly as in @image1 and @image2.

RIGHT woman: she starts with both hands gripping the folded waistband at her hips and the slit already at centre-front. She gives the waistband one small final tug to settle it, the hem swings slightly and settles, then she slides both hands onto her hips, elbows out, lifts her chin and looks at the camera with a confident expression, ending exactly like @image2. The slit stays exactly at centre-front the whole time, from hem to mid-thigh; the skirt never moves around her body. Her body stays square to the camera and her bare feet stay planted.

LEFT woman: outfit unchanged (open grey pinstripe shirt over a white tee, black side-slit midi skirt, white sneakers, ivory crossbody bag, sunglasses). Head tilted down looking at her bag, long wavy hair falling forward over one shoulder and partly across her sunglasses, both hands on the bag.

Physics: the heavy rib knit swings a little after the tug and settles straight; the two slit edges part naturally showing a sliver of both knees; fingers visibly grip the fabric; nothing clips; soft contact shadows under the feet.

Avoid: the slit moving, disappearing or doubling, the skirt changing length or shape, the body turning, camera movement, cuts, text, logos, extra people, warped hands, extra fingers.
```

#### 방법 2: 제자리 한 바퀴 턴으로 가리기 — 이미지 추가 없이
옷이 혼자 도는 건 못 해도, **사람이 한 바퀴 도는 동작**은 영상 모델이 잘 만듭니다. 등을 보이는 순간에 트임 위치가 바뀌게 해서 회전을 감춰요. 원본과 동작은 다르지만 릴스 전환으로는 자연스러워요.

**C3-SPIN: @image1 = K3, @image2 = K4 · 길이 3초**
```
@image1 = opening frame (keyframe K3), @image2 = closing frame (keyframe K4). One continuous 3-second locked-off shot, vertical 9:16, no camera movement, no cuts. Keep the room, lighting, framing, both women's faces and every garment exactly as in @image1 and @image2.

RIGHT woman: 0.0–1.0s she hooks both thumbs inside her skirt waistband and rolls it down once into a neat 4 cm black fold band. 1.0–2.0s she does one quick, playful full 360-degree turn on the spot on the balls of her bare feet, arms slightly out; her long wavy hair and the skirt hem flare outward; her back faces the camera for a moment, and when she comes around to face the camera again the slit sits exactly at centre-front. 2.0–3.0s she stops square to the camera, the hem swings and settles, and she plants both hands on her hips, elbows out, chin up, confident expression, ending exactly like @image2: slit centre-front from hem to mid-thigh.

LEFT woman: outfit unchanged (open grey pinstripe shirt over a white tee, black side-slit midi skirt, white sneakers, ivory crossbody bag, sunglasses). She stays in place and tilts her head down toward her bag, hair falling forward over one shoulder.

Physics: the turn has real momentum and centrifugal flare in the hair and hem, then settles; she turns around her own vertical axis and finishes on the same floor spot; feet pivot without sliding; nothing clips.

Avoid: the slit fading in while she faces the camera, a second slit, the skirt changing length, the LEFT woman moving or turning, camera movement, cuts, text, logos, extra people, warped hands.
```

**C4: @image1 = K4, @image2 = K5 · 길이 2초 (원본 6.5–8.5s)**
```
Vertical 9:16 split-screen fashion reel, 1080x1920, 30fps, photorealistic. One continuous locked-off tripod shot: absolutely no camera movement, no zoom, no pan, no handheld shake, no cut to close-up. Camera at hip height (1.05 m), perfectly level and frontal, 26mm-equivalent lens, deep focus, both full bodies sharp from head to toe at all times, nothing cropped. Clean, calm beige monochrome look, realistic smartphone-creator footage, true-to-life skin texture, no beauty filter.

References: @image1 = opening frame (keyframe K4). @image2 = closing frame (keyframe K5). The shot opens on exactly the composition, outfits and poses of @image1 and finishes on exactly the composition, outfits and poses of @image2, as one continuous shot. Duration 2 seconds.

Background: The room is exactly as in the reference images: the back wall is a seamless warm greige limestone-textured plaster surface with soft cloudy mottling and very fine pores, matte finish; no artwork, no outlets, no windows, no curtains, no furniture. At the far left edge (0–6% of frame width) a perpendicular side wall in the same stone forms a clean inside corner, marked by a thin vertical recessed shadow line. The wall meets the floor along a crisp straight horizontal line at 77% of frame height, with a slim recessed shadow gap and no baseboard. Floor: large-format square light beige-grey stone tiles (about 60 cm) with soft cloudy veining, matte-honed finish and hairline grout lines receding in gentle perspective. Lighting: soft, even, diffused frontal daylight as if from a large overcast window behind the camera, about 5200K neutral-warm, very low contrast, no hard shadows, only soft contact shadows under each foot and faint soft shading in the left corner.

Model: Both figures are the same woman shown in @image1 and @image2; keep her face, hair, skin tone and body exactly as in those images. The same woman appears twice side by side (identical twin composite): East Asian woman in her mid-20s, tall and slender with long legs and narrow shoulders, about 168 cm; fair, clear porcelain skin with a soft natural glow; long dark-brown hair falling past the chest in soft loose waves with a centre part and face-framing front strands; soft natural straight brows, gentle almond eyes, small nose, soft rosy-pink lips; minimal natural makeup; small silver hoop earrings and a delicate thin gold pendant necklace; natural short nails. Both faces, hair and bodies are identical to each other and stay consistent in every frame; long hair moves with head turns and settles naturally.

Layout: LEFT figure centred at 25% of frame width, RIGHT figure centred at 75%; both stand on the tile floor about 0.6 m in front of the wall with feet at 88% of frame height and the top of the head at 30% of frame height, same scale, about 1.2 m apart, bodies facing camera. The top 25% of the frame is clean empty wall, reserved for text added later in editing. Both figures keep their floor positions for the whole shot.

LEFT figure (WEARING) wears, unchanged for the entire shot: oversized white heavyweight cotton crew-neck T-shirt with dropped shoulders, hip length, untucked and loose; over it an unbuttoned oversized light-grey fine-pinstripe cotton button-down shirt, sleeves loosely pushed below the elbows, hem at upper thigh, open front hanging straight; black ribbed-knit midi pencil skirt, mid-calf length, high elastic waistband, side slit on the right thigh; minimal white smooth-leather low-top sneakers; small ivory smooth-leather dome bag on a thin strap worn crossbody from left shoulder to right hip; black-lens thin-metal-frame sunglasses on her face. She never changes or removes any garment; she only makes small idle fidgets.

RIGHT figure (STYLING) at the start (as in @image1) wears: fitted white cotton baby tee with short cap sleeves, waist length, neatly tucked into the same black ribbed-knit midi pencil skirt with the waistband folded over once into a neat 4 cm band and the skirt rotated so the slit sits exactly centre-front, opening from the hem to mid-thigh; barefoot; no sunglasses, no bag, no outer layer.

RIGHT figure (STYLING) at the end (as in @image2) wears: light-grey cropped crew-neck fine-knit cardigan with six small buttons all fastened, hem ending exactly at the folded waistband so no tee shows at the waist, sleeves to the wrist, the white tee neckline just visible at the collar; under it a fitted white cotton baby tee with short cap sleeves, waist length, neatly tucked in; the same black ribbed-knit midi pencil skirt with the waistband folded over once into a neat 4 cm band and the skirt rotated so the slit sits exactly centre-front, opening from the hem to mid-thigh; slim black smartwatch on the left wrist; barefoot; no sunglasses, no bag.

Only the RIGHT figure changes clothes. Garment changes that are not physically shown happen as crisp 2–3 frame snap cuts on the RIGHT figure only, with slight motion blur; the background, lighting and LEFT figure continue uninterrupted. Once a garment is set, its shape, colour, button count and slit position stay constant.

Action: RIGHT figure: raises her right arm overhead and swings a light-grey cropped knit cardigan around her shoulders like a cape; it lands softly; she slides both arms into the sleeves, arms spreading wide, then fastens the buttons top to bottom with both hands and finishes by tugging the left cuff; the hem rests exactly at the folded waistband. LEFT figure: keeps fiddling with the bag, then lifts her head, puts her left hand on her hip and gives a small pout.

Physics: physically accurate motion and cloth simulation with real gravity and inertia. The light cotton shirt billows and settles in about 0.6 s and falls in an arc when tossed; jersey tees move softly; the heavy ribbed knit skirt swings slowly with slight lag behind the hips and parts naturally at the slit; the fine-knit cardigan drapes softly; dropped shoes and bags fall straight down and bounce once on the stone tiles; removed items leave the frame and never reappear. Feet stay planted on the tiles with soft contact shadows unless deliberately lifted; no sliding or floating. Weight shifts follow the centre of mass over the supporting foot. Hands have five correctly jointed fingers and visibly grip the garments they handle; fabric never clips through the body.

Avoid: camera movement, zoom, cuts to close-up, any text, captions, subtitles, logos, brand marks or watermark, curtains, artwork, outlets or furniture, extra people, merged figures, the two figures looking different from each other, outfit swapping between left and right, clothing or shoes from the reference image, warped hands, extra fingers, floating objects, clothing clipping, melting or morphing fabric, distorted legs, missing feet, plastic skin, oversaturation, blur, low resolution.
```

**C5: @image1 = K5, @image2 = K6 · 길이 3초 (원본 8.5–11s)**
```
Vertical 9:16 split-screen fashion reel, 1080x1920, 30fps, photorealistic. One continuous locked-off tripod shot: absolutely no camera movement, no zoom, no pan, no handheld shake, no cut to close-up. Camera at hip height (1.05 m), perfectly level and frontal, 26mm-equivalent lens, deep focus, both full bodies sharp from head to toe at all times, nothing cropped. Clean, calm beige monochrome look, realistic smartphone-creator footage, true-to-life skin texture, no beauty filter.

References: @image1 = opening frame (keyframe K5). @image2 = closing frame (keyframe K6). The shot opens on exactly the composition, outfits and poses of @image1 and finishes on exactly the composition, outfits and poses of @image2, as one continuous shot. Duration 3 seconds.

Background: The room is exactly as in the reference images: the back wall is a seamless warm greige limestone-textured plaster surface with soft cloudy mottling and very fine pores, matte finish; no artwork, no outlets, no windows, no curtains, no furniture. At the far left edge (0–6% of frame width) a perpendicular side wall in the same stone forms a clean inside corner, marked by a thin vertical recessed shadow line. The wall meets the floor along a crisp straight horizontal line at 77% of frame height, with a slim recessed shadow gap and no baseboard. Floor: large-format square light beige-grey stone tiles (about 60 cm) with soft cloudy veining, matte-honed finish and hairline grout lines receding in gentle perspective. Lighting: soft, even, diffused frontal daylight as if from a large overcast window behind the camera, about 5200K neutral-warm, very low contrast, no hard shadows, only soft contact shadows under each foot and faint soft shading in the left corner.

Model: Both figures are the same woman shown in @image1 and @image2; keep her face, hair, skin tone and body exactly as in those images. The same woman appears twice side by side (identical twin composite): East Asian woman in her mid-20s, tall and slender with long legs and narrow shoulders, about 168 cm; fair, clear porcelain skin with a soft natural glow; long dark-brown hair falling past the chest in soft loose waves with a centre part and face-framing front strands; soft natural straight brows, gentle almond eyes, small nose, soft rosy-pink lips; minimal natural makeup; small silver hoop earrings and a delicate thin gold pendant necklace; natural short nails. Both faces, hair and bodies are identical to each other and stay consistent in every frame; long hair moves with head turns and settles naturally.

Layout: LEFT figure centred at 25% of frame width, RIGHT figure centred at 75%; both stand on the tile floor about 0.6 m in front of the wall with feet at 88% of frame height and the top of the head at 30% of frame height, same scale, about 1.2 m apart, bodies facing camera. The top 25% of the frame is clean empty wall, reserved for text added later in editing. Both figures keep their floor positions for the whole shot.

LEFT figure (WEARING) wears, unchanged for the entire shot: oversized white heavyweight cotton crew-neck T-shirt with dropped shoulders, hip length, untucked and loose; over it an unbuttoned oversized light-grey fine-pinstripe cotton button-down shirt, sleeves loosely pushed below the elbows, hem at upper thigh, open front hanging straight; black ribbed-knit midi pencil skirt, mid-calf length, high elastic waistband, side slit on the right thigh; minimal white smooth-leather low-top sneakers; small ivory smooth-leather dome bag on a thin strap worn crossbody from left shoulder to right hip; black-lens thin-metal-frame sunglasses on her face. She never changes or removes any garment; she only makes small idle fidgets.

RIGHT figure (STYLING) at the start (as in @image1) wears: light-grey cropped crew-neck fine-knit cardigan with six small buttons all fastened, hem ending exactly at the folded waistband so no tee shows at the waist, sleeves to the wrist, the white tee neckline just visible at the collar; under it a fitted white cotton baby tee with short cap sleeves, waist length, neatly tucked in; the same black ribbed-knit midi pencil skirt with the waistband folded over once into a neat 4 cm band and the skirt rotated so the slit sits exactly centre-front, opening from the hem to mid-thigh; slim black smartwatch on the left wrist; barefoot; no sunglasses, no bag.

RIGHT figure (STYLING) at the end (as in @image2) wears: light-grey cropped crew-neck fine-knit cardigan with six small buttons all fastened, hem ending exactly at the folded waistband so no tee shows at the waist, sleeves to the wrist, the white tee neckline just visible at the collar; under it a fitted white cotton baby tee with short cap sleeves, waist length, neatly tucked in; the same black ribbed-knit midi pencil skirt with the waistband folded over once into a neat 4 cm band and the skirt rotated so the slit sits exactly centre-front, opening from the hem to mid-thigh; slim black smartwatch on the left wrist; retro white-and-silver chunky running sneakers with grey suede overlays, laces tied; hair tied up in a sleek mid-height ponytail with a thin black hair tie, smooth pulled-back crown, the long wavy length falling down between her shoulder blades, two soft face-framing strands at the temples, ears and silver hoops visible (only the RIGHT figure; the LEFT figure keeps her hair down loose); no hat; no sunglasses, no bag.

Only the RIGHT figure changes clothes. Garment changes that are not physically shown happen as crisp 2–3 frame snap cuts on the RIGHT figure only, with slight motion blur; the background, lighting and LEFT figure continue uninterrupted. Once a garment is set, its shape, colour, button count and slit position stay constant.

Action: RIGHT figure: snap cut — she holds a pair of retro white-and-silver sneakers by the heels, one in each hand at waist height, showing them to camera; she lifts her right knee, leans forward and pulls a sneaker on with both hands while looking up at the camera, steps down, the other already on; then raises both hands behind her head, gathers all her long wavy hair into a sleek mid-height ponytail and loops a thin black hair tie around it twice, then lowers her arms; the ponytail swings once and settles. LEFT figure: grabs her shirt placket, glances to the side, then adjusts her collar.

Physics: physically accurate motion and cloth simulation with real gravity and inertia. The light cotton shirt billows and settles in about 0.6 s and falls in an arc when tossed; jersey tees move softly; the heavy ribbed knit skirt swings slowly with slight lag behind the hips and parts naturally at the slit; the fine-knit cardigan drapes softly; dropped shoes and bags fall straight down and bounce once on the stone tiles; removed items leave the frame and never reappear. Feet stay planted on the tiles with soft contact shadows unless deliberately lifted; no sliding or floating. Weight shifts follow the centre of mass over the supporting foot. Hands have five correctly jointed fingers and visibly grip the garments they handle; fabric never clips through the body.

Avoid: camera movement, zoom, cuts to close-up, any text, captions, subtitles, logos, brand marks or watermark, curtains, artwork, outlets or furniture, extra people, merged figures, the two figures looking different from each other, outfit swapping between left and right, clothing or shoes from the reference image, warped hands, extra fingers, floating objects, clothing clipping, melting or morphing fabric, distorted legs, missing feet, plastic skin, oversaturation, blur, low resolution.
```

**C6: @image1 = K6, @image2 = K7 · 길이 4초 (원본 11–14.8s)**
```
Vertical 9:16 split-screen fashion reel, 1080x1920, 30fps, photorealistic. One continuous locked-off tripod shot: absolutely no camera movement, no zoom, no pan, no handheld shake, no cut to close-up. Camera at hip height (1.05 m), perfectly level and frontal, 26mm-equivalent lens, deep focus, both full bodies sharp from head to toe at all times, nothing cropped. Clean, calm beige monochrome look, realistic smartphone-creator footage, true-to-life skin texture, no beauty filter.

References: @image1 = opening frame (keyframe K6). @image2 = closing frame (keyframe K7). The shot opens on exactly the composition, outfits and poses of @image1 and finishes on exactly the composition, outfits and poses of @image2, as one continuous shot. Duration 4 seconds.

Background: The room is exactly as in the reference images: the back wall is a seamless warm greige limestone-textured plaster surface with soft cloudy mottling and very fine pores, matte finish; no artwork, no outlets, no windows, no curtains, no furniture. At the far left edge (0–6% of frame width) a perpendicular side wall in the same stone forms a clean inside corner, marked by a thin vertical recessed shadow line. The wall meets the floor along a crisp straight horizontal line at 77% of frame height, with a slim recessed shadow gap and no baseboard. Floor: large-format square light beige-grey stone tiles (about 60 cm) with soft cloudy veining, matte-honed finish and hairline grout lines receding in gentle perspective. Lighting: soft, even, diffused frontal daylight as if from a large overcast window behind the camera, about 5200K neutral-warm, very low contrast, no hard shadows, only soft contact shadows under each foot and faint soft shading in the left corner.

Model: Both figures are the same woman shown in @image1 and @image2; keep her face, hair, skin tone and body exactly as in those images. The same woman appears twice side by side (identical twin composite): East Asian woman in her mid-20s, tall and slender with long legs and narrow shoulders, about 168 cm; fair, clear porcelain skin with a soft natural glow; long dark-brown hair falling past the chest in soft loose waves with a centre part and face-framing front strands; soft natural straight brows, gentle almond eyes, small nose, soft rosy-pink lips; minimal natural makeup; small silver hoop earrings and a delicate thin gold pendant necklace; natural short nails. Both faces, hair and bodies are identical to each other and stay consistent in every frame; long hair moves with head turns and settles naturally.

Layout: LEFT figure centred at 25% of frame width, RIGHT figure centred at 75%; both stand on the tile floor about 0.6 m in front of the wall with feet at 88% of frame height and the top of the head at 30% of frame height, same scale, about 1.2 m apart, bodies facing camera. The top 25% of the frame is clean empty wall, reserved for text added later in editing. Both figures keep their floor positions for the whole shot.

LEFT figure (WEARING) wears, unchanged for the entire shot: oversized white heavyweight cotton crew-neck T-shirt with dropped shoulders, hip length, untucked and loose; over it an unbuttoned oversized light-grey fine-pinstripe cotton button-down shirt, sleeves loosely pushed below the elbows, hem at upper thigh, open front hanging straight; black ribbed-knit midi pencil skirt, mid-calf length, high elastic waistband, side slit on the right thigh; minimal white smooth-leather low-top sneakers; small ivory smooth-leather dome bag on a thin strap worn crossbody from left shoulder to right hip; black-lens thin-metal-frame sunglasses on her face. She never changes or removes any garment; she only makes small idle fidgets.

RIGHT figure (STYLING) at the start (as in @image1) wears: light-grey cropped crew-neck fine-knit cardigan with six small buttons all fastened, hem ending exactly at the folded waistband so no tee shows at the waist, sleeves to the wrist, the white tee neckline just visible at the collar; under it a fitted white cotton baby tee with short cap sleeves, waist length, neatly tucked in; the same black ribbed-knit midi pencil skirt with the waistband folded over once into a neat 4 cm band and the skirt rotated so the slit sits exactly centre-front, opening from the hem to mid-thigh; slim black smartwatch on the left wrist; retro white-and-silver chunky running sneakers with grey suede overlays, laces tied; hair tied up in a sleek mid-height ponytail with a thin black hair tie, smooth pulled-back crown, the long wavy length falling down between her shoulder blades, two soft face-framing strands at the temples, ears and silver hoops visible (only the RIGHT figure; the LEFT figure keeps her hair down loose); no hat; no sunglasses, no bag.

RIGHT figure (STYLING) at the end (as in @image2) wears: hair tied up in a sleek mid-height ponytail with a thin black hair tie, smooth pulled-back crown, the long wavy length falling down between her shoulder blades, two soft face-framing strands at the temples, ears and silver hoops visible (only the RIGHT figure; the LEFT figure keeps her hair down loose); no hat; black sunglasses; light-grey cropped crew-neck fine-knit cardigan with six small buttons all fastened, hem ending exactly at the folded waistband so no tee shows at the waist, sleeves to the wrist, the white tee neckline just visible at the collar; under it a fitted white cotton baby tee with short cap sleeves, waist length, neatly tucked in; the same black ribbed-knit midi pencil skirt with the waistband folded over once into a neat 4 cm band and the skirt rotated so the slit sits exactly centre-front, opening from the hem to mid-thigh; retro white-and-silver chunky running sneakers with grey suede overlays, laces tied; slim black smartwatch on the left wrist; carrying a black woven-leather east-west tote bag with two short handles in her left hand.

Only the RIGHT figure changes clothes. Garment changes that are not physically shown happen as crisp 2–3 frame snap cuts on the RIGHT figure only, with slight motion blur; the background, lighting and LEFT figure continue uninterrupted. Once a garment is set, its shape, colour, button count and slit position stay constant.

Action: RIGHT figure: lowers her hands from her freshly tied ponytail, which swings once and settles; snap cut — black sunglasses on and she lifts a black woven-leather tote into frame with her left hand at waist height, then lets it hang low by both handles; she shifts weight onto her right leg and bends her left knee forward so the leg appears through the centre-front slit, the skirt panels parting naturally; right hand rests on her thigh; she holds a cool, confident final pose, shoulders, hips and face square to the camera, looking straight into the lens. LEFT figure: stays square to the camera the whole time; she touches her hair at her right ear, then slides her hand lightly to the side of her neck, lifts her chin level and looks straight into the lens. Final frame: both women stand facing the camera head-on, bodies and faces frontal, looking straight into the lens; neither turns her head or body.

Physics: physically accurate motion and cloth simulation with real gravity and inertia. The light cotton shirt billows and settles in about 0.6 s and falls in an arc when tossed; jersey tees move softly; the heavy ribbed knit skirt swings slowly with slight lag behind the hips and parts naturally at the slit; the fine-knit cardigan drapes softly; dropped shoes and bags fall straight down and bounce once on the stone tiles; removed items leave the frame and never reappear. Feet stay planted on the tiles with soft contact shadows unless deliberately lifted; no sliding or floating. Weight shifts follow the centre of mass over the supporting foot. Hands have five correctly jointed fingers and visibly grip the garments they handle; fabric never clips through the body.

Avoid: camera movement, zoom, cuts to close-up, any text, captions, subtitles, logos, brand marks or watermark, curtains, artwork, outlets or furniture, extra people, merged figures, the two figures looking different from each other, outfit swapping between left and right, clothing or shoes from the reference image, warped hands, extra fingers, floating objects, clothing clipping, melting or morphing fabric, distorted legs, missing feet, plastic skin, oversaturation, blur, low resolution.
```

### 4-C. 최소 구성 (키프레임 4장 · 5초 × 3클립)
> ⚠️ 클립2(K3→K5)에는 스커트 회전이 들어 있어 같은 문제가 생깁니다. 이 구간은 4-B의 C3 방법 1(점프컷) 또는 방법 2(턴)로 따로 만드는 걸 권장해요.
마찬가지로 @image1 = 시작, @image2 = 끝 두 장만 올립니다.

**클립1: @image1 = K1, @image2 = K3 · 길이 5초**
```
Vertical 9:16 split-screen fashion reel, 1080x1920, 30fps, photorealistic. One continuous locked-off tripod shot: absolutely no camera movement, no zoom, no pan, no handheld shake, no cut to close-up. Camera at hip height (1.05 m), perfectly level and frontal, 26mm-equivalent lens, deep focus, both full bodies sharp from head to toe at all times, nothing cropped. Clean, calm beige monochrome look, realistic smartphone-creator footage, true-to-life skin texture, no beauty filter.

References: @image1 = opening frame (keyframe K1). @image2 = closing frame (keyframe K3). The shot opens on exactly the composition, outfits and poses of @image1 and finishes on exactly the composition, outfits and poses of @image2, as one continuous shot. Duration 5 seconds.

Background: The room is exactly as in the reference images: the back wall is a seamless warm greige limestone-textured plaster surface with soft cloudy mottling and very fine pores, matte finish; no artwork, no outlets, no windows, no curtains, no furniture. At the far left edge (0–6% of frame width) a perpendicular side wall in the same stone forms a clean inside corner, marked by a thin vertical recessed shadow line. The wall meets the floor along a crisp straight horizontal line at 77% of frame height, with a slim recessed shadow gap and no baseboard. Floor: large-format square light beige-grey stone tiles (about 60 cm) with soft cloudy veining, matte-honed finish and hairline grout lines receding in gentle perspective. Lighting: soft, even, diffused frontal daylight as if from a large overcast window behind the camera, about 5200K neutral-warm, very low contrast, no hard shadows, only soft contact shadows under each foot and faint soft shading in the left corner.

Model: Both figures are the same woman shown in @image1 and @image2; keep her face, hair, skin tone and body exactly as in those images. The same woman appears twice side by side (identical twin composite): East Asian woman in her mid-20s, tall and slender with long legs and narrow shoulders, about 168 cm; fair, clear porcelain skin with a soft natural glow; long dark-brown hair falling past the chest in soft loose waves with a centre part and face-framing front strands; soft natural straight brows, gentle almond eyes, small nose, soft rosy-pink lips; minimal natural makeup; small silver hoop earrings and a delicate thin gold pendant necklace; natural short nails. Both faces, hair and bodies are identical to each other and stay consistent in every frame; long hair moves with head turns and settles naturally.

Layout: LEFT figure centred at 25% of frame width, RIGHT figure centred at 75%; both stand on the tile floor about 0.6 m in front of the wall with feet at 88% of frame height and the top of the head at 30% of frame height, same scale, about 1.2 m apart, bodies facing camera. The top 25% of the frame is clean empty wall, reserved for text added later in editing. Both figures keep their floor positions for the whole shot.

LEFT figure (WEARING) wears, unchanged for the entire shot: oversized white heavyweight cotton crew-neck T-shirt with dropped shoulders, hip length, untucked and loose; over it an unbuttoned oversized light-grey fine-pinstripe cotton button-down shirt, sleeves loosely pushed below the elbows, hem at upper thigh, open front hanging straight; black ribbed-knit midi pencil skirt, mid-calf length, high elastic waistband, side slit on the right thigh; minimal white smooth-leather low-top sneakers; small ivory smooth-leather dome bag on a thin strap worn crossbody from left shoulder to right hip; black-lens thin-metal-frame sunglasses on her face. She never changes or removes any garment; she only makes small idle fidgets.

RIGHT figure (STYLING) at the start (as in @image1) wears: oversized white heavyweight cotton crew-neck T-shirt with dropped shoulders, hip length, untucked and loose; over it an unbuttoned oversized light-grey fine-pinstripe cotton button-down shirt, sleeves loosely pushed below the elbows, hem at upper thigh, open front hanging straight; black ribbed-knit midi pencil skirt, mid-calf length, high elastic waistband, side slit on the right thigh; minimal white smooth-leather low-top sneakers; small ivory smooth-leather dome bag on a thin strap worn crossbody from left shoulder to right hip; holding the black-lens thin-metal-frame sunglasses in her right hand.

RIGHT figure (STYLING) at the end (as in @image2) wears: fitted white cotton baby tee with short cap sleeves, waist length, neatly tucked into a black ribbed-knit midi pencil skirt, mid-calf length, high waistband smooth and unfolded, its slit sitting at her right side seam so it is not visible from the front; barefoot; no sunglasses, no bag, no outer layer.

Only the RIGHT figure changes clothes. Garment changes that are not physically shown happen as crisp 2–3 frame snap cuts on the RIGHT figure only, with slight motion blur; the background, lighting and LEFT figure continue uninterrupted. Once a garment is set, its shape, colour, button count and slit position stay constant.

Action: RIGHT figure: pulls her sunglasses off and drops them to the floor at her right; lifts the crossbody bag strap over her head and lets the bag fall straight down; rolls the grey shirt back off both shoulders, the light cotton billowing behind her, and tosses it down to her left where it crumples on the carpet; kicks off her right sneaker, then lifts her left knee and pulls the left sneaker off with her right hand, balancing on the bare right foot. LEFT figure: runs fingers through her hair, tucks it behind her right ear, then lowers both hands to the bag. Then: RIGHT figure: sets her left foot down barefoot, then holds up a fitted white baby tee by its shoulders in front of her body for a beat; quick snap cut — the tee is on, she pulls the hem down with both hands, smooths the sides and tucks it into the skirt, then stands straight with arms at her sides. LEFT figure: smooths her shirt at the waist, flips her hair with her right hand, then returns to a neutral stance.

Physics: physically accurate motion and cloth simulation with real gravity and inertia. The light cotton shirt billows and settles in about 0.6 s and falls in an arc when tossed; jersey tees move softly; the heavy ribbed knit skirt swings slowly with slight lag behind the hips and parts naturally at the slit; the fine-knit cardigan drapes softly; dropped shoes and bags fall straight down and bounce once on the stone tiles; removed items leave the frame and never reappear. Feet stay planted on the tiles with soft contact shadows unless deliberately lifted; no sliding or floating. Weight shifts follow the centre of mass over the supporting foot. Hands have five correctly jointed fingers and visibly grip the garments they handle; fabric never clips through the body.

Avoid: camera movement, zoom, cuts to close-up, any text, captions, subtitles, logos, brand marks or watermark, curtains, artwork, outlets or furniture, extra people, merged figures, the two figures looking different from each other, outfit swapping between left and right, clothing or shoes from the reference image, warped hands, extra fingers, floating objects, clothing clipping, melting or morphing fabric, distorted legs, missing feet, plastic skin, oversaturation, blur, low resolution.
```

**클립2: @image1 = K3, @image2 = K5 · 길이 5초**
```
Vertical 9:16 split-screen fashion reel, 1080x1920, 30fps, photorealistic. One continuous locked-off tripod shot: absolutely no camera movement, no zoom, no pan, no handheld shake, no cut to close-up. Camera at hip height (1.05 m), perfectly level and frontal, 26mm-equivalent lens, deep focus, both full bodies sharp from head to toe at all times, nothing cropped. Clean, calm beige monochrome look, realistic smartphone-creator footage, true-to-life skin texture, no beauty filter.

References: @image1 = opening frame (keyframe K3). @image2 = closing frame (keyframe K5). The shot opens on exactly the composition, outfits and poses of @image1 and finishes on exactly the composition, outfits and poses of @image2, as one continuous shot. Duration 5 seconds.

Background: The room is exactly as in the reference images: the back wall is a seamless warm greige limestone-textured plaster surface with soft cloudy mottling and very fine pores, matte finish; no artwork, no outlets, no windows, no curtains, no furniture. At the far left edge (0–6% of frame width) a perpendicular side wall in the same stone forms a clean inside corner, marked by a thin vertical recessed shadow line. The wall meets the floor along a crisp straight horizontal line at 77% of frame height, with a slim recessed shadow gap and no baseboard. Floor: large-format square light beige-grey stone tiles (about 60 cm) with soft cloudy veining, matte-honed finish and hairline grout lines receding in gentle perspective. Lighting: soft, even, diffused frontal daylight as if from a large overcast window behind the camera, about 5200K neutral-warm, very low contrast, no hard shadows, only soft contact shadows under each foot and faint soft shading in the left corner.

Model: Both figures are the same woman shown in @image1 and @image2; keep her face, hair, skin tone and body exactly as in those images. The same woman appears twice side by side (identical twin composite): East Asian woman in her mid-20s, tall and slender with long legs and narrow shoulders, about 168 cm; fair, clear porcelain skin with a soft natural glow; long dark-brown hair falling past the chest in soft loose waves with a centre part and face-framing front strands; soft natural straight brows, gentle almond eyes, small nose, soft rosy-pink lips; minimal natural makeup; small silver hoop earrings and a delicate thin gold pendant necklace; natural short nails. Both faces, hair and bodies are identical to each other and stay consistent in every frame; long hair moves with head turns and settles naturally.

Layout: LEFT figure centred at 25% of frame width, RIGHT figure centred at 75%; both stand on the tile floor about 0.6 m in front of the wall with feet at 88% of frame height and the top of the head at 30% of frame height, same scale, about 1.2 m apart, bodies facing camera. The top 25% of the frame is clean empty wall, reserved for text added later in editing. Both figures keep their floor positions for the whole shot.

LEFT figure (WEARING) wears, unchanged for the entire shot: oversized white heavyweight cotton crew-neck T-shirt with dropped shoulders, hip length, untucked and loose; over it an unbuttoned oversized light-grey fine-pinstripe cotton button-down shirt, sleeves loosely pushed below the elbows, hem at upper thigh, open front hanging straight; black ribbed-knit midi pencil skirt, mid-calf length, high elastic waistband, side slit on the right thigh; minimal white smooth-leather low-top sneakers; small ivory smooth-leather dome bag on a thin strap worn crossbody from left shoulder to right hip; black-lens thin-metal-frame sunglasses on her face. She never changes or removes any garment; she only makes small idle fidgets.

RIGHT figure (STYLING) at the start (as in @image1) wears: fitted white cotton baby tee with short cap sleeves, waist length, neatly tucked into a black ribbed-knit midi pencil skirt, mid-calf length, high waistband smooth and unfolded, its slit sitting at her right side seam so it is not visible from the front; barefoot; no sunglasses, no bag, no outer layer.

RIGHT figure (STYLING) at the end (as in @image2) wears: light-grey cropped crew-neck fine-knit cardigan with six small buttons all fastened, hem ending exactly at the folded waistband so no tee shows at the waist, sleeves to the wrist, the white tee neckline just visible at the collar; under it a fitted white cotton baby tee with short cap sleeves, waist length, neatly tucked in; the same black ribbed-knit midi pencil skirt with the waistband folded over once into a neat 4 cm band and the skirt rotated so the slit sits exactly centre-front, opening from the hem to mid-thigh; slim black smartwatch on the left wrist; barefoot; no sunglasses, no bag.

Only the RIGHT figure changes clothes. Garment changes that are not physically shown happen as crisp 2–3 frame snap cuts on the RIGHT figure only, with slight motion blur; the background, lighting and LEFT figure continue uninterrupted. Once a garment is set, its shape, colour, button count and slit position stay constant.

Action: RIGHT figure (the skirt rotates, her body does not): she hooks both thumbs inside the waistband and folds it down once into a neat 4 cm band; then she grips the folded waistband at both hips and, in three short tugs like turning a ring, her right hand pushes the fabric forward toward her navel while her left hand pulls it back around her left hip, so the whole skirt slides around her waist and the slit travels from the camera-left edge of the skirt, over the front of her right thigh, to exact centre-front; her shoulders, hips, knees and feet stay square to the camera, she never turns or steps, and the slit never fades or pops in; she smooths the knit and plants both hands on her hips, elbows out, chin up. LEFT figure: lowers her head to look at her bag, hair falling forward over her face. Then: RIGHT figure: raises her right arm overhead and swings a light-grey cropped knit cardigan around her shoulders like a cape; it lands softly; she slides both arms into the sleeves, arms spreading wide, then fastens the buttons top to bottom with both hands and finishes by tugging the left cuff; the hem rests exactly at the folded waistband. LEFT figure: keeps fiddling with the bag, then lifts her head, puts her left hand on her hip and gives a small pout.

Physics: physically accurate motion and cloth simulation with real gravity and inertia. The light cotton shirt billows and settles in about 0.6 s and falls in an arc when tossed; jersey tees move softly; the heavy ribbed knit skirt swings slowly with slight lag behind the hips and parts naturally at the slit; the fine-knit cardigan drapes softly; dropped shoes and bags fall straight down and bounce once on the stone tiles; removed items leave the frame and never reappear. Feet stay planted on the tiles with soft contact shadows unless deliberately lifted; no sliding or floating. Weight shifts follow the centre of mass over the supporting foot. Hands have five correctly jointed fingers and visibly grip the garments they handle; fabric never clips through the body.

Avoid: camera movement, zoom, cuts to close-up, any text, captions, subtitles, logos, brand marks or watermark, curtains, artwork, outlets or furniture, extra people, merged figures, the two figures looking different from each other, outfit swapping between left and right, clothing or shoes from the reference image, warped hands, extra fingers, floating objects, clothing clipping, melting or morphing fabric, distorted legs, missing feet, plastic skin, oversaturation, blur, low resolution.
```

**클립3: @image1 = K5, @image2 = K7 · 길이 5초**
```
Vertical 9:16 split-screen fashion reel, 1080x1920, 30fps, photorealistic. One continuous locked-off tripod shot: absolutely no camera movement, no zoom, no pan, no handheld shake, no cut to close-up. Camera at hip height (1.05 m), perfectly level and frontal, 26mm-equivalent lens, deep focus, both full bodies sharp from head to toe at all times, nothing cropped. Clean, calm beige monochrome look, realistic smartphone-creator footage, true-to-life skin texture, no beauty filter.

References: @image1 = opening frame (keyframe K5). @image2 = closing frame (keyframe K7). The shot opens on exactly the composition, outfits and poses of @image1 and finishes on exactly the composition, outfits and poses of @image2, as one continuous shot. Duration 5 seconds.

Background: The room is exactly as in the reference images: the back wall is a seamless warm greige limestone-textured plaster surface with soft cloudy mottling and very fine pores, matte finish; no artwork, no outlets, no windows, no curtains, no furniture. At the far left edge (0–6% of frame width) a perpendicular side wall in the same stone forms a clean inside corner, marked by a thin vertical recessed shadow line. The wall meets the floor along a crisp straight horizontal line at 77% of frame height, with a slim recessed shadow gap and no baseboard. Floor: large-format square light beige-grey stone tiles (about 60 cm) with soft cloudy veining, matte-honed finish and hairline grout lines receding in gentle perspective. Lighting: soft, even, diffused frontal daylight as if from a large overcast window behind the camera, about 5200K neutral-warm, very low contrast, no hard shadows, only soft contact shadows under each foot and faint soft shading in the left corner.

Model: Both figures are the same woman shown in @image1 and @image2; keep her face, hair, skin tone and body exactly as in those images. The same woman appears twice side by side (identical twin composite): East Asian woman in her mid-20s, tall and slender with long legs and narrow shoulders, about 168 cm; fair, clear porcelain skin with a soft natural glow; long dark-brown hair falling past the chest in soft loose waves with a centre part and face-framing front strands; soft natural straight brows, gentle almond eyes, small nose, soft rosy-pink lips; minimal natural makeup; small silver hoop earrings and a delicate thin gold pendant necklace; natural short nails. Both faces, hair and bodies are identical to each other and stay consistent in every frame; long hair moves with head turns and settles naturally.

Layout: LEFT figure centred at 25% of frame width, RIGHT figure centred at 75%; both stand on the tile floor about 0.6 m in front of the wall with feet at 88% of frame height and the top of the head at 30% of frame height, same scale, about 1.2 m apart, bodies facing camera. The top 25% of the frame is clean empty wall, reserved for text added later in editing. Both figures keep their floor positions for the whole shot.

LEFT figure (WEARING) wears, unchanged for the entire shot: oversized white heavyweight cotton crew-neck T-shirt with dropped shoulders, hip length, untucked and loose; over it an unbuttoned oversized light-grey fine-pinstripe cotton button-down shirt, sleeves loosely pushed below the elbows, hem at upper thigh, open front hanging straight; black ribbed-knit midi pencil skirt, mid-calf length, high elastic waistband, side slit on the right thigh; minimal white smooth-leather low-top sneakers; small ivory smooth-leather dome bag on a thin strap worn crossbody from left shoulder to right hip; black-lens thin-metal-frame sunglasses on her face. She never changes or removes any garment; she only makes small idle fidgets.

RIGHT figure (STYLING) at the start (as in @image1) wears: light-grey cropped crew-neck fine-knit cardigan with six small buttons all fastened, hem ending exactly at the folded waistband so no tee shows at the waist, sleeves to the wrist, the white tee neckline just visible at the collar; under it a fitted white cotton baby tee with short cap sleeves, waist length, neatly tucked in; the same black ribbed-knit midi pencil skirt with the waistband folded over once into a neat 4 cm band and the skirt rotated so the slit sits exactly centre-front, opening from the hem to mid-thigh; slim black smartwatch on the left wrist; barefoot; no sunglasses, no bag.

RIGHT figure (STYLING) at the end (as in @image2) wears: hair tied up in a sleek mid-height ponytail with a thin black hair tie, smooth pulled-back crown, the long wavy length falling down between her shoulder blades, two soft face-framing strands at the temples, ears and silver hoops visible (only the RIGHT figure; the LEFT figure keeps her hair down loose); no hat; black sunglasses; light-grey cropped crew-neck fine-knit cardigan with six small buttons all fastened, hem ending exactly at the folded waistband so no tee shows at the waist, sleeves to the wrist, the white tee neckline just visible at the collar; under it a fitted white cotton baby tee with short cap sleeves, waist length, neatly tucked in; the same black ribbed-knit midi pencil skirt with the waistband folded over once into a neat 4 cm band and the skirt rotated so the slit sits exactly centre-front, opening from the hem to mid-thigh; retro white-and-silver chunky running sneakers with grey suede overlays, laces tied; slim black smartwatch on the left wrist; carrying a black woven-leather east-west tote bag with two short handles in her left hand.

Only the RIGHT figure changes clothes. Garment changes that are not physically shown happen as crisp 2–3 frame snap cuts on the RIGHT figure only, with slight motion blur; the background, lighting and LEFT figure continue uninterrupted. Once a garment is set, its shape, colour, button count and slit position stay constant.

Action: RIGHT figure: snap cut — she holds a pair of retro white-and-silver sneakers by the heels, one in each hand at waist height, showing them to camera; she lifts her right knee, leans forward and pulls a sneaker on with both hands while looking up at the camera, steps down, the other already on; then raises both hands behind her head, gathers all her long wavy hair into a sleek mid-height ponytail and loops a thin black hair tie around it twice, then lowers her arms; the ponytail swings once and settles. LEFT figure: grabs her shirt placket, glances to the side, then adjusts her collar. Then: RIGHT figure: lowers her hands from her freshly tied ponytail, which swings once and settles; snap cut — black sunglasses on and she lifts a black woven-leather tote into frame with her left hand at waist height, then lets it hang low by both handles; she shifts weight onto her right leg and bends her left knee forward so the leg appears through the centre-front slit, the skirt panels parting naturally; right hand rests on her thigh; she holds a cool, confident final pose, shoulders, hips and face square to the camera, looking straight into the lens. LEFT figure: stays square to the camera the whole time; she touches her hair at her right ear, then slides her hand lightly to the side of her neck, lifts her chin level and looks straight into the lens. Final frame: both women stand facing the camera head-on, bodies and faces frontal, looking straight into the lens; neither turns her head or body.

Physics: physically accurate motion and cloth simulation with real gravity and inertia. The light cotton shirt billows and settles in about 0.6 s and falls in an arc when tossed; jersey tees move softly; the heavy ribbed knit skirt swings slowly with slight lag behind the hips and parts naturally at the slit; the fine-knit cardigan drapes softly; dropped shoes and bags fall straight down and bounce once on the stone tiles; removed items leave the frame and never reappear. Feet stay planted on the tiles with soft contact shadows unless deliberately lifted; no sliding or floating. Weight shifts follow the centre of mass over the supporting foot. Hands have five correctly jointed fingers and visibly grip the garments they handle; fabric never clips through the body.

Avoid: camera movement, zoom, cuts to close-up, any text, captions, subtitles, logos, brand marks or watermark, curtains, artwork, outlets or furniture, extra people, merged figures, the two figures looking different from each other, outfit swapping between left and right, clothing or shoes from the reference image, warped hands, extra fingers, floating objects, clothing clipping, melting or morphing fabric, distorted legs, missing feet, plastic skin, oversaturation, blur, low resolution.
```

### 4-A. (선택) 15초 한 번에 생성
키프레임 7장을 순서대로 올립니다: @image1 = K1 … @image7 = K7.

길이: 15초 · 비율: 9:16
```
Vertical 9:16 split-screen fashion reel, 1080x1920, 30fps, photorealistic. One continuous locked-off tripod shot: absolutely no camera movement, no zoom, no pan, no handheld shake, no cut to close-up. Camera at hip height (1.05 m), perfectly level and frontal, 26mm-equivalent lens, deep focus, both full bodies sharp from head to toe at all times, nothing cropped. Clean, calm beige monochrome look, realistic smartphone-creator footage, true-to-life skin texture, no beauty filter.

References: @image1–@image7 = keyframes K1–K7 at 0.0s, 2.5s, 5.0s, 6.5s, 8.5s, 11.0s and 14.0s: at each of those moments the video matches that keyframe's composition, outfits and poses exactly. Keyframes are moments inside one continuous locked shot, never shown as separate images or slides. Duration 15 seconds.

Background: The room is exactly as in the reference images: the back wall is a seamless warm greige limestone-textured plaster surface with soft cloudy mottling and very fine pores, matte finish; no artwork, no outlets, no windows, no curtains, no furniture. At the far left edge (0–6% of frame width) a perpendicular side wall in the same stone forms a clean inside corner, marked by a thin vertical recessed shadow line. The wall meets the floor along a crisp straight horizontal line at 77% of frame height, with a slim recessed shadow gap and no baseboard. Floor: large-format square light beige-grey stone tiles (about 60 cm) with soft cloudy veining, matte-honed finish and hairline grout lines receding in gentle perspective. Lighting: soft, even, diffused frontal daylight as if from a large overcast window behind the camera, about 5200K neutral-warm, very low contrast, no hard shadows, only soft contact shadows under each foot and faint soft shading in the left corner.

Model: Both figures are the same woman shown in the reference images; keep her face, hair, skin tone and body exactly as in those images. The same woman appears twice side by side (identical twin composite): East Asian woman in her mid-20s, tall and slender with long legs and narrow shoulders, about 168 cm; fair, clear porcelain skin with a soft natural glow; long dark-brown hair falling past the chest in soft loose waves with a centre part and face-framing front strands; soft natural straight brows, gentle almond eyes, small nose, soft rosy-pink lips; minimal natural makeup; small silver hoop earrings and a delicate thin gold pendant necklace; natural short nails. Both faces, hair and bodies are identical to each other and stay consistent in every frame; long hair moves with head turns and settles naturally.

Layout: LEFT figure centred at 25% of frame width, RIGHT figure centred at 75%; both stand on the tile floor about 0.6 m in front of the wall with feet at 88% of frame height and the top of the head at 30% of frame height, same scale, about 1.2 m apart, bodies facing camera. The top 25% of the frame is clean empty wall, reserved for text added later in editing. Both figures keep their floor positions for the whole shot.

LEFT figure (WEARING) wears, unchanged for the entire shot: oversized white heavyweight cotton crew-neck T-shirt with dropped shoulders, hip length, untucked and loose; over it an unbuttoned oversized light-grey fine-pinstripe cotton button-down shirt, sleeves loosely pushed below the elbows, hem at upper thigh, open front hanging straight; black ribbed-knit midi pencil skirt, mid-calf length, high elastic waistband, side slit on the right thigh; minimal white smooth-leather low-top sneakers; small ivory smooth-leather dome bag on a thin strap worn crossbody from left shoulder to right hip; black-lens thin-metal-frame sunglasses on her face. She never changes or removes any garment; she only makes small idle fidgets.

RIGHT figure (STYLING) starts (as in @image1) in exactly the same outfit as the LEFT figure: oversized white heavyweight cotton crew-neck T-shirt with dropped shoulders, hip length, untucked and loose; over it an unbuttoned oversized light-grey fine-pinstripe cotton button-down shirt, sleeves loosely pushed below the elbows, hem at upper thigh, open front hanging straight; black ribbed-knit midi pencil skirt, mid-calf length, high elastic waistband, side slit on the right thigh; minimal white smooth-leather low-top sneakers; small ivory smooth-leather dome bag on a thin strap worn crossbody from left shoulder to right hip; black-lens thin-metal-frame sunglasses on her face.

RIGHT figure (STYLING) ends (as in @image7) in the styled look: hair tied up in a sleek mid-height ponytail with a thin black hair tie, smooth pulled-back crown, the long wavy length falling down between her shoulder blades, two soft face-framing strands at the temples, ears and silver hoops visible (only the RIGHT figure; the LEFT figure keeps her hair down loose); no hat; black sunglasses; light-grey cropped crew-neck fine-knit cardigan with six small buttons all fastened, hem ending exactly at the folded waistband so no tee shows at the waist, sleeves to the wrist, the white tee neckline just visible at the collar; under it a fitted white cotton baby tee with short cap sleeves, waist length, neatly tucked in; the same black ribbed-knit midi pencil skirt with the waistband folded over once into a neat 4 cm band and the skirt rotated so the slit sits exactly centre-front, opening from the hem to mid-thigh; retro white-and-silver chunky running sneakers with grey suede overlays, laces tied; slim black smartwatch on the left wrist; carrying a black woven-leather east-west tote bag with two short handles in her left hand.

Only the RIGHT figure changes clothes. Garment changes that are not physically shown happen as crisp 2–3 frame snap cuts on the RIGHT figure only, with slight motion blur; the background, lighting and LEFT figure continue uninterrupted. Once a garment is set, its shape, colour, button count and slit position stay constant.

Timeline (the LEFT figure keeps her outfit unchanged for the entire video and only makes small idle fidgets; the RIGHT figure starts in the same outfit and restyles item by item into Outfit B, with each change landing on a beat roughly every 1.5–2 seconds; garment swaps that are not physically shown happen as crisp 2–3 frame snap cuts with slight motion blur, while background and LEFT figure continue uninterrupted).
0.0s ANCHOR: the frame matches @image1 (K1).

0.0–0.5s  LEFT: right hand on top of head, sliding fingers through hair. RIGHT: pulls sunglasses off with right hand and flicks them down out of frame to her right.
0.5–1.0s  LEFT: tucks hair behind right ear. RIGHT: lifts the crossbody strap over her head with both hands; bag drops to the floor at her right, falling straight down.
1.0–1.5s  LEFT: lowers hands to the bag. RIGHT: rolls the grey shirt off both shoulders, arms swinging back; shirt billows behind her and is tossed down to her left, falling in an arc and crumpling below frame.
1.5–2.5s  LEFT: still, looking at camera, chin down. RIGHT: kicks off the right sneaker, then lifts left knee to hip height, leans forward and pulls off the left sneaker with her right hand; now barefoot in the oversized white tee and skirt.
2.5s ANCHOR: the frame matches @image2 (K2).
2.5–3.5s  LEFT: both hands at waist smoothing her shirt. RIGHT: snap cut — she holds a fitted white baby tee by its shoulders in front of her torso, showing it to camera; the tee sways slightly.
3.5–4.5s  LEFT: flips hair with right hand, head tilts right. RIGHT: snap cut — baby tee on; she pulls the hem down with both hands, elbows out, then smooths the sides and tucks it into the skirt.
4.5–5.5s  LEFT: neutral, hands by bag. RIGHT: stands straight and symmetrical, arms at sides, barefoot.
5.0s ANCHOR: the frame matches @image3 (K3).
5.5–6.5s  LEFT: looks down at bag, hair falls forward. RIGHT: hooks both thumbs into the waistband, folds it down once, twists the skirt so the slit travels from her right side to centre-front, then places hands on hips; heavy knit swings and settles.
6.5s ANCHOR: the frame matches @image4 (K4).
6.5–7.5s  LEFT: still looking down, fiddling with bag. RIGHT: raises right arm overhead and swings the grey cropped knit cardigan around her shoulders like a cape; it lands on her shoulders, she pushes both arms into the sleeves, arms spreading wide.
7.5–8.5s  LEFT: hand on hip, chin up, slight pout. RIGHT: buttons the cardigan from chest down with both hands, then adjusts the left cuff; hem sits at the waist.
8.5s ANCHOR: the frame matches @image5 (K5).
8.5–9.5s  LEFT: grabs her shirt placket with right hand. RIGHT: snap cut — holds the silver retro sneakers, one in each hand by the heel, at waist height, presenting them to camera.
9.5–10.5s LEFT: hands at waist, glances aside. RIGHT: lifts right knee, leans forward and pulls the sneaker on with both hands, looking up at camera; sets the foot down; both sneakers now on.
10.5–11.5s LEFT: adjusts shirt collar. RIGHT: raises both hands behind her head, gathers her long hair into a sleek mid-height ponytail and loops a thin black hair tie around it; the ponytail swings and settles. LEFT keeps her hair down.
11.0s ANCHOR: the frame matches @image6 (K6).
11.5–12.5s LEFT: touches hair at right ear. RIGHT: snap cut — black sunglasses on, she lifts the black woven tote into frame at waist height with her left hand, then lets it hang.
12.5–14.0s LEFT: stays square to the camera, hand lightly to the side of her neck, chin level, looking straight into the lens. RIGHT: shifts weight to right leg, bends left knee forward so the leg shows through the centre-front slit, tote hanging low in front of her shin, right hand on thigh, cool confident gaze straight into the lens, shoulders and hips square to the camera. Hold final pose to end: both women face the camera head-on, neither turns her head or body.
14.0s ANCHOR: the frame matches @image7 (K7).

Physics: physically accurate motion and cloth simulation with real gravity and inertia. The light cotton shirt billows and settles in about 0.6 s and falls in an arc when tossed; jersey tees move softly; the heavy ribbed knit skirt swings slowly with slight lag behind the hips and parts naturally at the slit; the fine-knit cardigan drapes softly; dropped shoes and bags fall straight down and bounce once on the stone tiles; removed items leave the frame and never reappear. Feet stay planted on the tiles with soft contact shadows unless deliberately lifted; no sliding or floating. Weight shifts follow the centre of mass over the supporting foot. Hands have five correctly jointed fingers and visibly grip the garments they handle; fabric never clips through the body.

Avoid: camera movement, zoom, cuts to close-up, any text, captions, subtitles, logos, brand marks or watermark, curtains, artwork, outlets or furniture, extra people, merged figures, the two figures looking different from each other, outfit swapping between left and right, clothing or shoes from the reference image, warped hands, extra fingers, floating objects, clothing clipping, melting or morphing fabric, distorted legs, missing feet, plastic skin, oversaturation, blur, low resolution.
```

---

## 5. 편집 마무리 체크리스트
- 텍스트: 상단 중앙 "Wearing vs Styling"(볼드 산세리프, 검정), 각 인물 위 "wearing" / "styling"(세리프, 소문자). 원본 위치값은 0-1 표 참고.
- 오디오: 원본은 비트마다 아이템 교체 → 음원 BPM에 맞춰 클립 경계(2.5/5/6.5/8.5/11s)를 비트에 스냅.
- 왼쪽이 오른쪽보다 "덜 꾸민" 느낌이 나도록 왼쪽 색보정은 그대로, 오른쪽만 살짝 대비 +5 정도로 차이 두기(선택).
- 브랜드 아이템이 있으면 K0/OUTFIT B의 해당 아이템 문장만 교체.
