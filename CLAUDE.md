# Working rules for this project (fashion reels: video analysis → keyframe / video prompts)

Whenever the user asks for "analyze this video", "keyframes", "image prompts" or "video prompts", follow every rule below by default, without being asked again. Replies to the user are in Korean.

## 1. Analyze the original video (measure, don't guess)
- Extract frames with ffmpeg: a 4fps contact sheet for the overall flow, 10fps strips for the motion sections, and full-resolution frames at each keyframe moment.
- Overlay a pixel grid on the frames and **measure** the positions of the waistband, hem, bodice hem, hands, props and so on against body landmarks (navel, bust, armpits, hip bone, shin, ankle, floor). Never write positions from memory or guesswork.
- Split every section into **continuous motion** or **jump cut** (props appearing from nowhere, clothes changing instantly). Record the exact timestamps.
- Sample colours from the frames and give approximate hex codes. Also record the light direction, shadow direction, wall, baseboard, floor plank direction, and camera height and framing.

## 2. Keyframe image prompts
- Default layout is a split screen: **left = WEARING (static), right = STYLING (changing)**, unless the user says otherwise. Define "camera-left/right = viewer's view; the model's right = camera-left".
- The user supplies the model's face and body, so never describe the face, ethnicity or body. Write "use the woman from the reference image; ignore her outfit, jewellery, background, text", plus "no necklace or bracelet unless stated".
- Write prompts in English. **Each prompt is at most 3,000 characters and self-contained, including the negative line** (Seedream has no negative field, so put it at the end as `AVOID:`). Give the character count of each prompt.
- For every object include its **size (cm), position (body landmark), direction, colour (hex), material, texture and sheen**.
- Physics rules (mandatory):
  - Fixed garment length: e.g. "non-stretch skirt, 105cm; the hem rises exactly as far as the waistband is lifted; layers worn over it never change its length". Give the hem height in cm above the floor plus a body landmark.
  - Gravity and tension: loose fabric hangs straight down, the hem is an open flat edge (no ballooning), taut parts are stated as taut, chains hang vertically under the bag's weight.
  - Describe layering in **top-to-bottom order** (what covers what, which strip is visible where).
  - Separate **held** items from **worn** items explicitly ("She HOLDS, not wears").
  - Use AVOID to block the likely misreadings (bare midriff, skirt dropping back to the waist, double layers, a necklace carried over from the reference, and so on).
- Before delivering, compare against the original frames again: waistband and hem heights, how far the garment covers the body, hand positions.

## 3. Video prompts
- Reference mode: name images only as `@image1`, `@image2` (and `@image3` when needed). State "@image1 is the exact opening frame, @image2 the exact closing frame".
- By default, **chain them into a continuous reel: KF1→KF2, KF2→KF3, … KFn→KFn+1** (Wan reference mode, the same approach as the previous reel, `wearing_vs_styling/PROMPTS.md` on branch `claude/blissful-volta-fco2gt`).
- **Keep the number of clips to a minimum** to save credits: group consecutive keyframes into clips of up to 4 images (`@image1`–`@image4`). Each clip starts on the keyframe the previous clip ended on, so clips join without a jump (e.g. 8 keyframes → 3 clips: KF1-3, KF3-5, KF5-8). Never make one clip per keyframe pair by default. In clips with snap cuts, state that they change only the right panel's props and pose and are not scene cuts (no reframing, no light change); clips without jump cuts say "ONE CONTINUOUS TAKE, no cut" and contain no snap-cut sentence at all.
- **Never use 5 seconds for every clip.** Set each clip's length to the matching section of the original (2–4 seconds, minimum 2), and write `Duration N seconds` into the prompt. Per-section timestamps start at 0. No speed change should be needed. Tell the user to turn prompt enhancement off.
- Handle jump-cut sections (props appearing, clothes changing instantly) as **"one crisp 2–3 frame snap cut on the RIGHT panel only, with slight motion blur; wall, light and LEFT panel continue uninterrupted"**. Write the state right after the cut in detail.
- Clips that use only one image get only `@image1`.
- Write the timeline in seconds (or %), with each hand's movement path, direction, distance in cm and the fabric reaction. Locked tripod camera, no cuts, left (wearing) panel completely still apart from breathing and blinking.
- At most 3,000 characters each. Include an AVOID line (morphing, objects appearing, cuts, extra fingers, face change, left panel moving, skirt length change, etc.).
- Editing notes: speed up relative to the original timing, and use one continuous left panel across the whole sequence.

## 4. Generation (Higgsfield)
- Image model: Seedream 5.5 (`seedream_5_5`), 9:16, 2k. Crop the reference image to **one person with the text removed** before uploading.
- At most 4 jobs run at once. Submit in batches and wait for each.
- Spend credits only within what was asked. When the user says "don't use credits", do the work locally only.
- Check every result and report honestly which frames follow the prompt and which don't.

## 5. Output format
- Prompts go in code blocks ready to paste, one per keyframe or clip. Also save them to a file (scratchpad).
- Keep explanations short: a table plus the key points.
