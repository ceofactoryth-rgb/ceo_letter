# 04 — พรอมต์รายช็อต scene03 สำหรับ Nano Banana และ Wan 2.2 (Opus)

71.2 วินาที · 21 ช็อตในไทม์ไลน์ · ภาพ AI 14 ภาพ + เฟรมจบ 1 ภาพ · คลิป 5 คลิป

- **ภาพนิ่ง:** Nano Banana Pro ในแอป Gemini (ผู้ใช้ทำเอง) หรือ Clip Bot (ภาพอ้างอิงที่ผ่านแล้ว + SDXL img2img)
- **วิดีโอ:** Wan 2.2 image-to-video บนเครื่อง เฉพาะช็อต 🎬 ท่าเดียว ขยับน้อย กล้องนิ่ง (Wan ทำกล้องเคลื่อน การเดิน และรายละเอียดเล็กๆ ได้ไม่ดี)
- **ตัวเรนเดอร์:** ป้ายชื่อ การ์ด ซับ แฟลชขาว ภาพค้าง ขอบแดง จอดับ และการเคลื่อนกล้องของภาพนิ่ง

ป้ายประเภทช็อต: 🖼 ภาพนิ่ง (ตัวเรนเดอร์เคลื่อนกล้องให้) · 🎬 ภาพนิ่งแล้วทำคลิปใน Wan · 🃏 การ์ดที่ตัวเรนเดอร์วาดเอง

**กฎเหล็กทุกภาพ** (ซ้ำไว้ในพรอมต์แล้ว): (1) ไม่มีตัวอักษร ตัวเลข ไอคอน หรือโลโก้ จอโทรศัพท์เป็นแผ่นสีเรียบ (2) ไม่มีหน้าคนในแถบ 58–68% ของความสูงภาพ (3) ไม่มีชื่อธนาคาร บริษัทขนส่ง หรือหน่วยงานจริง (4) คนร้ายเป็นเงาเทาไร้หน้า ห้ามดูเหมือนตำรวจ ไม่มีเครื่องแบบ ยศ ตรา ป้าย หรือธง

---

## การตั้งค่า

**Nano Banana:** ใช้การตั้งค่าเดียวกับ scene01/04 (Pro, 9:16, 2K, บอกบทบาทของภาพอ้างอิงทุกภาพ, แชตละสถานที่, ภาพผิดนิดเดียวให้แก้ด้วย "Edit this image")
- ภาพจอโทรศัพท์ทำในแชตเดียวกัน เพราะ S12 และ S13 ต้องแก้จาก S01 ให้กรอบตรงกันเป๊ะ
- **Clip Bot:** ใช้พรอมต์และลำดับภาพอ้างอิงเดียวกัน ภาพที่สั่ง "Edit this image" ให้ใช้ภาพต้นทางเป็นภาพตั้งต้นของ img2img แบบ denoise ต่ำ นิ้ว แท่งเขียว และจุดส้มจะได้ไม่เลื่อน

**Wan 2.2 (image-to-video)**
- 9:16 (เช่น 480×832 หรือ 720×1280) ความยาวปกติของ workflow (81 เฟรม ราว 5 วินาที) ตัวเรนเดอร์ครอป ตัด หรือบีบให้พอดีช็อตตาม `clip_fit` / `clip_start` / `clip_speed` ใน scene.json
- S04, S12, S13 ใช้เฟรมจบถ้า workflow รองรับ first–last frame ถ้าไม่รองรับให้ทำตามหมายเหตุของช็อต
- พรอมต์: ท่าเดียว ขยับช้า ปิดด้วย `Static camera.` + KLING-STYLE · Negative: KLING-NEG + `camera movement, zoom, pan, walking, text on screen, icons, numbers`
- บันทึกเป็น `clips/<ID>.mp4`

---

## บล็อกที่ใช้ซ้ำ

**STYLE, FRAME, KEEP, NO-TEXT, KLING-STYLE, KLING-NEG** ใช้บล็อกเดียวกับ scene01/04 (KLING-STYLE และ KLING-NEG ใช้กับ Wan ได้เลย)
ตัวละคร **BAITOEY, MOM, UNCLE SOM** ใช้คำบรรยายเดียวกับ scene01/04 และแนบภาพ sheet ทุกครั้ง

**SCREEN** (ทุกภาพที่เห็นจอโทรศัพท์)
```
The phone screen is a plain flat colour field: no text, letters, numbers, icons, app interface, caller name, timer, bank, courier or agency name, and no logos.
```
สถานะของจอ ใส่ต่อจาก SCREEN ตามที่ช็อตเรียก
- **SCREEN-COLD** (สายคนร้าย) `The screen is a flat cold blue-grey field (#2B3A52) that casts a cold bluish glow on the fingers.`
- **SCREEN-WARM** (สายแม่) `The screen is a flat warm orange field (#E7A35A) with a soft warm glow.`
- **HELD-DOT** (สายแม่ที่พักไว้) `A small round warm orange dot (#E7A35A), about one tenth of the screen width, glows at the top edge of the screen, centred.`
- **GREEN-BAR** (ปุ่มยืนยันโอน) `One plain rounded green bar (#3FB56E) lies across the lower part of the screen, with nothing written on it.`

**SCAMMER**
```
A faceless grey head-and-shoulders silhouette, flat slate grey (#4A5260) with a slightly darker edge (#2F3540), sitting in an empty grey office-like room. No eyes, no mouth, no facial features, no clothing details. No uniform, no badge, no rank insignia, no logo, no sign, no flag, no emblem. It must not look like a police officer or any real agency.
```

**LIVING-EVE** (ใช้คู่กับ `../scene01/refs/living_master.png` และเอากล่องกระดาษออก เพราะเบาะแสของตอนนี้คือ "ไม่มีพัสดุ")
```
The same narrow row-house living room as the layout reference, in the evening: dry tiled floor, the warm ceiling bulb switched on (#E7A35A), a low plain wooden coffee table in the middle of the floor, the old fridge on the left, the wooden staircase on the right, deep navy shadows (#1B2440). Remove the cardboard boxes: no boxes, parcels or envelopes anywhere in the room.
```

**KITCHEN** (จาก scene01 S04 ตัดนาฬิกาแขวนออกเพราะมีตัวเลข)
```
A small Thai home kitchen at night in warm orange light (#E7A35A): a wooden table with a rice cooker and a thermos, rattan baskets on shelves, a red-and-cream checkered tablecloth (#8E2B2B, #F3E6C9), a plain wooden chair, soft glow, gentle vignette.
```

**ALLEY-DRY** (ซอยเดิมแต่แห้ง scene01/refs ไม่มีไฟล์ alley_master)
```
A narrow Thai soi at night with a dry road, a single pale street lamp (#F1EBD3), the neighbour's two-storey house across the soi with one lit window, a wooden stool near the gate, deep navy sky (#1B2440), heavy dark vignette.
```

---

## ขั้น 0 — ภาพอ้างอิง

ใช้ภาพที่ผ่านแล้วของ scene01: `../scene01/refs/baitoey_sheet.png`, `mom_sheet.png`, `uncle_som_sheet.png`, `living_master.png` (ผังห้องนั่งเล่น)

**`refs/callroom_master.png`** · 9:16 (ใหม่ ภาพในจอวิดีโอคอล)
```
STYLE. Vertical 9:16. An empty grey office-like room seen straight-on at chest height, as if on a video call: plain cool-grey walls (#5A6270) darkening toward the corners, the plain edge of a grey desk across the bottom, one empty grey office chair in the middle, flat soft overhead light, nothing on the walls. No people. No signs, notice boards, flags, emblems, badges, certificates, shelves of files, windows or computer screens. It must not look like a police station or any real agency. NO-TEXT
```

ลำดับ: callroom_master → S01 → S12, S13 (แก้จาก S01) → S02 → S03 (ต้นแบบห้องนั่งเล่น) → ที่เหลือ

---

## ขั้น 1–2 — รายช็อต

แทนชื่อบล็อกในพรอมต์ด้วยข้อความเต็ม พาธทั้งหมดนับจากโฟลเดอร์ `scene03/`

### ช่วง 1 — ฮุก

#### S01 · 0.0–2.2 · 🖼 กล้องนิ่ง · ภาพนี้ใช้ซ้ำใน S15 และเป็นต้นทางของ S12, S13
**Nano Banana** · Image 1 = `../scene01/refs/baitoey_sheet.png`
```
STYLE. Image 1 is the character BAITOEY; use only her skin tone and her yellow phone case. An extreme close-up of a smartphone with a thin yellow case (#F2C14E) held upright in her right hand; the screen fills most of the frame, its top edge at about 8% and its bottom edge at about 92% of the frame height. SCREEN SCREEN-COLD HELD-DOT, at about 11% from the top. GREEN-BAR, spanning about 25–75% of the width at about 78–84% of the frame height. Her thumb comes in from the lower right and hovers just above the right half of the green bar, partly covering it but not pressing it; a soft shadow under the thumb shows the small gap. The upper half of the screen is empty cold colour. Cold blue light on the thumb, heavy dark vignette. FRAME NO-TEXT
```
หมายเหตุ: แท่งเขียว จุดส้ม และนิ้วต้องตรงกันใน S01, S12, S13, S15 ทำ S12, S13 แล้วห้ามสั่ง S01 ใหม่

#### S02 · 2.2–6.0 · 🖼 กล้องดันเข้าช้าๆ · ใช้ซ้ำใน S09, S16a, S16b
**Nano Banana** · Image 1 = `refs/callroom_master.png`, Image 2 = `shots/S01.png`
```
STYLE. Image 1 is the room shown on the screen, Image 2 is the phone, hand and art style to match. A close-up of the same yellow-cased phone held in her hand; the screen fills most of the frame and shows a video call of the room in Image 1 with SCAMMER sitting in the chair, centred in the upper half of the frame: the head at about 28% from the top, the shoulders ending above 50%. Not a police officer: no uniform, badge, rank or emblem. HELD-DOT at the top edge of the screen. No green bar. No call buttons, names, timers or icons on top of the video. The cold screen light falls on the fingers gripping the phone edges. FRAME NO-TEXT
```

### ช่วง 2 — ปูเรื่อง

#### S03 · 6.0–9.9 · 🖼 กล้องดันเข้าช้ามาก · ป้าย "ใบเตย" ที่ (0.45, 0.20)
**Nano Banana** · Image 1 = `../scene01/refs/baitoey_sheet.png`, Image 2 = `../scene01/refs/living_master.png`
```
STYLE. Image 1 is BAITOEY, Image 2 is the room layout. LIVING-EVE. A medium-wide shot at sitting height: BAITOEY sits cross-legged on the floor beside the coffee table, eating dinner, a spoon in her hand. On the table: a bowl of rice and a glass of water with her yellow phone leaning against it, screen toward her. SCREEN SCREEN-WARM (a speakerphone call). Her head is at about 45% from the left and 30% from the top of the frame; the table top, bowl and phone sit in the lower quarter of the frame. Behind her: the old fridge and the wooden staircase. Cosy, safe and warm. KEEP FRAME NO-TEXT
```
หมายเหตุ: ต้นแบบลีลาของช็อตห้องนั่งเล่น · หัวไม่ตรงป้ายให้แก้ `overlays.at` ใน scene.json

#### S04 · 9.9–14.1 · 🎬 กล้องนิ่ง · ช็อตเบาะแส (โต๊ะว่าง ห้ามเน้น)
**Nano Banana (เฟรมเริ่ม → `shots/S04.png`)** · Image 1 = `../scene01/refs/baitoey_sheet.png`, Image 2 = `shots/S03.png`
```
STYLE. Same room, table and lighting as Image 2. A high-angle close-up looking down at the coffee table: a half-eaten bowl of rice, a glass of water, and the yellow phone leaning against the glass, screen toward the camera, SCREEN SCREEN-WARM. BAITOEY's hand (skin tone and mint sleeve from Image 1) holds a spoon at the edge of the frame. The table and the floor around it are bare: no boxes, parcels, courier bags, envelopes or packaging, no brand or company names. Ordinary, not dramatic. The phone sits in the upper half of the frame. FRAME NO-TEXT
```
**Nano Banana (เฟรมจบ → `shots/S04_end.png`)** แก้จากเฟรมเริ่มในแชตเดิม
```
Edit this image: the phone screen is now a flat cold blue-grey (#2B3A52) field with only a small warm orange dot (#E7A35A) at its top edge, no text or icons. The spoon now lies on the table and the hand reaches toward the phone. The light on the table turns slightly colder. Keep everything else exactly the same.
```
**Wan** · เฟรมเริ่ม S04 + เฟรมจบ S04_end (`clip_fit: fit` บีบทั้งคลิปให้พอดี 4.2 วินาที)
```
The phone buzzes on the wooden table with a small rattle; its warm orange screen turns cold blue-grey from the top down, leaving only a small orange dot at the top edge. The hand sets the spoon down and reaches toward the phone. Static camera. KLING-STYLE
```
ไม่มีเฟรมจบ: ลองเฟรมเริ่มอย่างเดียว ถ้าจอไม่เปลี่ยนสีให้ใช้ภาพนิ่ง (เสียงสั่นที่ 12.1 กับซับ #7 บอกว่าสายเข้าแทน)

### ช่วง 3 — ไต่ระดับ

#### S05 · 14.1–16.3 · 🖼 กล้องดันเข้าช้าๆ
**Nano Banana** · Image 1 = `../scene01/refs/baitoey_sheet.png`, Image 2 = `shots/S03.png`
```
STYLE. Same room and lighting as Image 2. An eye-level medium half-body shot of BAITOEY (Image 1) still sitting by the coffee table, frozen mid-meal: the yellow phone pressed to her ear, the spoon still in her other hand. Cold blue light from the phone touches her cheek and hair against the warm orange room light. Her head is centred at about 28% from the top of the frame. KEEP FRAME NO-TEXT
```

#### S06 · 16.3–19.4 · 🖼 กล้องเลื่อนข้างช้าๆ (`pan_right`)
**Nano Banana** · Image 1 = `../scene01/refs/baitoey_sheet.png`, Image 2 = `../scene01/refs/living_master.png`, Image 3 = `shots/S03.png`
```
STYLE. Image 1 is BAITOEY, Image 2 is the room layout, Image 3 is the lighting and art-style reference. LIVING-EVE. A three-quarter rear view: BAITOEY stands with her back to the camera near the cream wall, the yellow phone at her ear. Her long shadow stretches up the cream wall (#CFC4AE). At the bottom of the frame, on the coffee table: a half-eaten bowl of rice and an abandoned spoon. The mood cools: more navy in the shadows. Her head is at about 40% from the left and 25% from the top. KEEP FRAME NO-TEXT
```

#### S07 · 19.4–23.2 · 🖼 กล้องดันเข้าช้าๆ · พื้นหลังของการ์ด 1
**Nano Banana** · Image 1 = `../scene01/refs/baitoey_sheet.png`, Image 2 = `../scene01/refs/living_master.png`, Image 3 = `shots/S03.png`
```
STYLE. Image 1 is BAITOEY, Image 2 is the room layout, Image 3 is the art-style reference. LIVING-EVE. A medium half-body shot from a front three-quarter angle: BAITOEY stands beside the wooden staircase, the yellow phone at her ear, her free hand on her chest, shoulders hunched. On the wall behind her, her own shadow looks too big: a broad-shouldered head-and-shoulders shape with no details. Her head is at about 55% from the left and 27% from the top. KEEP FRAME NO-TEXT
```

#### S08 · 23.2–24.8 · 🖼 กล้องนิ่ง
**Nano Banana** · Image 1 = `shots/S01.png`, Image 2 = `shots/S03.png`
```
STYLE. Image 1 is the phone, hand and screen style, Image 2 gives the room colours. A close-up of BAITOEY's hand holding the yellow phone in front of her at chest height, screen toward the camera. SCREEN SCREEN-COLD HELD-DOT. No green bar. Behind the phone the room is a soft warm-orange blur. The phone sits in the upper two-thirds of the frame. FRAME NO-TEXT
```
หมายเหตุ: ตัด "จอค่อยๆ สว่างเป็นสีเทา" ออก เสียงติ๊ดที่ 23.2 บอกว่าวิดีโอคอลต่อแล้ว

#### S09 · 24.8–28.5 · 🖼 ใช้ภาพ S02 (`image_from`) · กล้องดันเข้าช้ามาก

#### S10 · 28.5–33.8 · 🃏 การ์ด 1 (8,595 ล้านบาท)
พื้นหลัง S07 เบลอ ตัวเลขนับขึ้นพร้อมซับ #18 ที่ 31.7 (`count_at: [3.2, 1.0]`)

#### S11 · 33.8–36.9 · 🖼 กล้องดันเข้า
**Nano Banana** · Image 1 = `../scene01/refs/baitoey_sheet.png`, Image 2 = `../scene01/refs/living_master.png`, Image 3 = `shots/S07.png`
```
STYLE. Image 1 is BAITOEY, Image 2 is the room layout, Image 3 is the art-style reference. LIVING-EVE, the warm light dimmer. A medium shot from slightly above: BAITOEY sits on the bottom step of the wooden staircase, holding the yellow phone in both hands at knee level, head bowed toward the screen. Cold blue light from the screen rises onto her face; dark shadows close in from the frame edges. Her head is at about 50% from the left and 30% from the top; the phone and her hands sit below 70% of the frame height. KEEP FRAME NO-TEXT
```

#### S12 · 36.9–39.0 · 🎬 กล้องนิ่ง · กรอบเดียวกับ S01
**Nano Banana (→ `shots/S12.png`)** แก้จาก S01 ในแชตเดิม
```
Edit this image: move the thumb down and away so it rests on the lower-right edge of the yellow case, clearly not over the green bar. Keep the screen, the green bar, the orange dot, the framing and everything else exactly the same. No text, numbers or icons.
```
**Wan** · เฟรมเริ่ม S12 + เฟรมจบ S01 (`clip_fit: fit`)
```
The thumb slowly slides up from the edge of the case toward the green bar and stops just above it without touching it. The small orange dot at the top edge pulses softly. Static camera. KLING-STYLE
```
Negative เพิ่ม: `pressing, tapping, screen changing colour` · ไม่มีเฟรมจบแล้วนิ้วไปผิดทาง ให้ใช้ภาพนิ่ง

### ช่วง 4 — หันเห

#### S13 · 39.0–42.1 · 🎬 กล้องนิ่ง · กรอบเดียวกับ S01
**Nano Banana (→ `shots/S13.png`)** แก้จาก S01 ในแชตเดิม
```
Edit this image: the thumb has moved up and its tip now rests on the small orange dot at the top edge of the screen. A soft warm orange glow spreads along the top edge of the screen and onto the thumb, so the thumb is lit half orange, half cold blue. The green bar stays at the bottom, uncovered. Keep the framing and everything else exactly the same. No text, numbers or icons.
```
**Wan** · เฟรมเริ่ม S01 + เฟรมจบ S13 (`clip_fit: fit`)
```
The thumb hesitates above the green bar, then lifts and moves up to touch the small orange dot at the top edge of the screen; a warm orange glow spreads along the top edge. Static camera. KLING-STYLE
```
ถ้าไม่มีเฟรมจบ ไม่ต้องทำคลิป ภาพนิ่ง S13 เล่าจังหวะนี้ได้ครบ · ตัดท่า "นิ้วกลับมาลอยใกล้แท่งเขียว" ตามบทออก เพราะ Wan ทำท่าไปแล้วกลับไม่ได้ S15 พานิ้วกลับไปที่แท่งเขียวแทน

#### S14 · 42.1–46.0 · 🎬 ภาพค้างที่ 45.2 · ป้าย "แม่" ที่ (0.50, 0.20) · `caption_shade`
**Nano Banana** · Image 1 = `../scene01/refs/mom_sheet.png`, Image 2 = `shots/S03.png`
```
STYLE. Image 1 is MOM, Image 2 is the art-style reference. KITCHEN. An eye-level medium half-body shot: MOM is halfway up from the chair beside the table, her old phone pressed to her ear, her other hand thrust out toward the camera as if to grab something. Alarmed and worried, not angry. Her head is centred horizontally at about 30% from the top; her outstretched hand stays above 55% of the frame height. Full warm orange light, the first warm kitchen shot of the episode. KEEP FRAME NO-TEXT
```
**Wan** · เฟรมเริ่มอย่างเดียว (ใช้ 3.1 วินาทีแรก แล้วค้างภาพ)
```
The mother rises quickly from her chair, phone at her ear, and pushes her free hand forward toward the camera in one urgent motion. Static camera. KLING-STYLE
```
Negative เพิ่ม: `mouth opening, lip sync, talking` · ลุกช้ากว่า 3 วินาที ใส่ `"clip_speed": 1.5`

### ช่วง 5 — หักมุม

#### S15 · 46.0–49.4 · 🎬 แฟลชขาว (ตัวเรนเดอร์ทำ) · ใช้ภาพ S01 ไม่ต้องสร้างภาพใหม่
**Wan** · เฟรมเริ่ม `shots/S01.png` → `clips/S15.mp4`
```
The thumb keeps hovering just above the green bar for a moment, then slowly pulls back away from the bar and curls into the palm. The small orange dot at the top edge glows a little brighter. Static camera. KLING-STYLE
```
Negative เพิ่ม: `pressing the bar, tapping, screen changing colour` · นิ้วควรเริ่มถอยที่ราว 1.7 วินาที (47.7 พร้อมกล่องแดง #27) ไม่ตรงให้ปรับ `clip_start` · ไม่มีคลิปจะใช้ภาพนิ่ง S01

#### S16a · 49.4–52.9 · 🖼 ใช้ภาพ S02 · ขอบแดงเลือดหมู (`edge`) · กล้องถอยออก

#### S16b · 52.9–53.4 · 🖼 ใช้ภาพ S02 ย้อมเกือบดำ (`tint` [0, 0, 0, 0.9]) = จอดับ
ไม่บังคับ: อยากได้เงาสะท้อนหลอดไฟตามบท ให้แก้ S02 เป็น `shots/S16b.png` ด้วย `Edit this image: the screen is switched off, flat black glass with a faint reflection of a warm ceiling bulb; the silhouette and the orange dot are gone. Keep everything else exactly the same.` แล้ว **ลบ `tint` ของ S16b** ไม่อย่างนั้นภาพนี้จะถูกย้อมดำด้วย

### ช่วง 6 — บทเรียน

#### S17 · 53.4–60.3 · 🃏 การ์ด 2 (ตำรวจไม่ต้องให้คุณโอนเงินเพื่อตรวจสอบ)
พื้นหลัง S18 เบลอ หัวข้อขึ้นพร้อมการ์ด ย่อหน้าแรกขึ้นที่ 55.2 (ซับ #31) ย่อหน้าที่สองที่ 57.0 (ซับ #32) ด้วย `reveal: [1.8, 3.6]` (ใส่เวลาครบทุกย่อหน้า ย่อหน้าแรกจึงรอเวลาด้วย)

#### S18 · 60.3–63.8 · 🖼 กล้องถอยออก · พื้นหลังของการ์ด 2 และ 3
**Nano Banana** · Image 1 = `../scene01/refs/baitoey_sheet.png`, Image 2 = `../scene01/refs/living_master.png`, Image 3 = `shots/S11.png`
```
STYLE. Image 1 is BAITOEY, Image 2 is the room layout, Image 3 shows the same staircase spot. LIVING-EVE. A medium shot from a slightly low angle: BAITOEY sits on the bottom step, the yellow phone lying face down on the step beside her, her hands released from it, shoulders relaxed, looking up at the warm ceiling bulb. The warm orange room light is back in full; no cold blue light anywhere. Relieved. Her head is at about 50% from the left and 28% from the top; the phone on the step sits below 70% of the frame height. KEEP FRAME NO-TEXT
```

#### S19 · 63.8–67.1 · 🃏 การ์ด 3 (โทร 1441 ทันที)
พื้นหลัง S18 เบลอ แถว 1441 ขึ้นแถบเน้นที่ 1.5 วินาทีพร้อมซับ #37 · บทให้การ์ดจางทับต้น S20 แต่ตัวเรนเดอร์ยังจางซ้อนไม่ได้ จึงตัดชน

### ช่วง 7 — ปิดท้าย

#### S20 · 67.1–71.2 · 🖼 กล้องถอยออก · ป้าย "ลุงสม" ที่ (0.55, 0.20) · ตัวเรนเดอร์จางดำท้ายช็อต
**Nano Banana** · Image 1 = `../scene01/refs/uncle_som_sheet.png`, Image 2 = `../scene01/refs/baitoey_sheet.png`, Image 3 = `../scene01/refs/living_master.png`
```
STYLE. Image 1 is UNCLE SOM, Image 2 is BAITOEY, Image 3 shows the house and its front door. A view from inside the house through the open front door at night; outside: ALLEY-DRY. UNCLE SOM stands just outside the doorway, his torch beam pointing down at the ground, his other hand holding up a small phone with a dark, switched-off screen to show her. Sheepish, telling a story. His head is at about 55% from the left and 30% from the top. At the bottom edge of the frame, the back of BAITOEY's shoulder and hair as she turns to look, below 70% of the frame height, no face. KEEP FRAME NO-TEXT
```

---

## เสียง

### เสียงพากย์: 1 แถวซับ = 1 ไฟล์ `vo/NN.wav`

ขั้นตอนเดียวกับ `../scene01/vo_elevenlabs.md` (1 ตัวละคร = 1 ไฟล์ แล้ว Clip Bot ตัดเป็น `vo/01.wav` ถึง `vo/39.wav`) ตัวเรนเดอร์วางแต่ละไฟล์ตรงเวลาเริ่มของซับแถวนั้น

| ผู้พูด | แถวซับ | เสียง |
|---|---|---|
| ผู้บรรยาย | 01–04, 09, 10, 13–18, 20, 21, 26–37, 39 (27 แถว) | เสียงเดิม ทุ้ม นิ่ง ช้า ไม่ตัดสินตัวเอก |
| ใบเตย | 06, 07, 11, 22, 23 | เสียงเดิม ใส เกรงใจคน |
| แม่ | 05, 24, 25 | เสียงเดิม อุ่น ตกใจแต่ไม่ดุ |
| ปลายสาย | 08, 12, 19 | **เสียงใหม่** กลางๆ เรียบ แบน เหมือนอ่านจากกระดาษ ห้ามเลียนวิธีพูดของเจ้าหน้าที่จริง ห้ามมีคำนำหน้า ยศ หรือชื่อหน่วยงาน |
| ลุงสม | 38 | เสียงเดิม แต่พูดเบา ช้า เขินๆ ไม่ตะโกน |

- บทและหมายเหตุการแสดงอยู่ใน `02_fable_script.md` ส่วน D ยกเว้น #1, #23, #24 ที่ใช้ข้อความใหม่ตาม `03_opus_review.md`
- คำอ่านตัวเลข: #16 "แปดเดือนแรกของปีหกเก้า", #18 "แปดพันห้าร้อยเก้าสิบห้าล้านบาท", #37 "โทร หนึ่ง สี่ สี่ หนึ่ง ทันที"
- **ฟิลเตอร์ลำโพงโทรศัพท์** (เช่น `highpass=f=300,lowpass=f=3400` ตอนมิกซ์ ไม่ต้องทำใน ElevenLabs)
  - ปลายสาย #08, #12, #19 ใส่ทุกแถว และเติมเสียงซ่าบางๆ
  - แม่ #05 ใส่ เพราะภาพอยู่ฝั่งใบเตย (เสียงออกจากลำโพงมือถือบนโต๊ะ)
  - แม่ #24, #25 ไม่ใส่ เพราะภาพตัดไปอยู่ฝั่งแม่ในครัวแล้ว
- แถวที่พูดเร็วชนเพดาน: #2, #4, #6, #8, #11, #35, #39 ถ้ายาวเกินช่องใช้ atempo ไม่เกิน 1.15 ถ้ายังไม่พอให้รายงาน Opus
- `vo/25.wav` ยาวไม่เกิน 1.6 วินาที ตัดหางทิ้งที่ 45.2 ไม่มีเสียงก้อง

### เสียงประกอบและดนตรี (`audio/ambience.wav`, `audio/music.wav` ยาวเต็ม 71.2 วินาที)

| เวลา | เสียง | แทร็ก |
|---|---|---|
| 0.0 | เสียงลากต่ำจางเข้า หึ่งอิเล็กทรอนิกส์เบาๆ | music / ambience |
| 2.2, 51.0 | ดนตรีกระแทก 1 ครั้งพร้อมกล่องแดง (#2 เบา, #29 ต่ำ) | music |
| 6.0 | ห้องอุ่น: ช้อนกระทบชาม ตู้เย็นหึ่ง (ตู้เย็นต่อถึง 16.3) | ambience |
| 12.1 | โทรศัพท์สั่นครืดบนโต๊ะไม้ เสียงลากต่ำกลับมา | ambience / music |
| 14.1 | ซ่าบางๆ ใต้เสียงปลายสาย | ambience |
| 16.3 | เสียงลากต่ำหนาขึ้น หัวใจเต้นเบาๆ 2 ครั้ง | music / ambience |
| 23.2 | ติ๊ดสั้น 1 ครั้ง (วิดีโอคอลต่อติด) | ambience |
| 24.8 | ดนตรีลากโน้ตเดียว คงที่ถึง 33.8 แล้วไต่ระดับ | music |
| 28.5, 53.4, 63.8 | ติ๊กตอนการ์ดขึ้น (หลังการ์ด 2 ดนตรีนิ่งและคลายลง) | ambience / music |
| 36.9 | หึ่งอิเล็กทรอนิกส์ดังขึ้น ดนตรีไต่ถึงจุดสูง แล้วค้างโน้ตสูง 39.0–42.1 | ambience / music |
| 42.1 | เก้าอี้ครูด ดนตรีกระแทก 1 ครั้ง | ambience / music |
| **45.2–46.0** | **เงียบสนิท** | ทุกแทร็ก |
| 46.0 | ฟึ่บสั้นๆ พร้อมแฟลชขาว แล้วเงียบ · 47.7 ใบเตยหายใจเข้าสั้น 1 ครั้ง | ambience |
| 52.9 | ตัดสาย "ตึ๊ด" แล้วเงียบถึง 53.4 | ambience |
| 60.3 | วางโทรศัพท์ "ตึก" หายใจออกยาว 1 ครั้ง ตู้เย็นหึ่งกลับมา | ambience |
| 66.6 | เคาะประตูเบาๆ 2 ครั้ง | ambience |
| 67.1 | จิ้งหรีดกลางคืน ดนตรีจบด้วยโน้ตเดียวค้าง | ambience / music |
| 70.9–71.2 | โทรศัพท์สั่น 1 ครั้งในความมืด (ต้องจบก่อน 71.2 ตัวเรนเดอร์ตัดเสียงที่ความยาวคลิป) | ambience |

### ความเงียบ 45.2–46.0 ต้องเงียบจริง
ตัวเรนเดอร์ปิดเสียงทุกแทร็กในช่วงนี้ให้เอง (`audio.silence` ใน scene.json) แต่ควรทำ `music.wav` และ `ambience.wav` ให้จางลงก่อนถึงช่วงนี้ จะได้ไม่ตัดฉับ และไม่มี VO ทับ (#25 จบภายใน 45.2, #26 เริ่ม 46.0) ภาพค้างนิ่งตลอดช่วงนี้ด้วย `freeze_at`

---

## สรุปไฟล์ที่ต้องได้

| โฟลเดอร์ | ไฟล์ |
|---|---|
| `refs/` | callroom_master (ใหม่) · ที่เหลือใช้ของ `../scene01/refs/` (baitoey_sheet, mom_sheet, uncle_som_sheet, living_master) |
| `shots/` | S01, S02, S03, S04, S04_end, S05, S06, S07, S08, S11, S12, S13, S14, S18, S20 (ภาพช็อต 14 + เฟรมจบ 1) · S16b ไม่บังคับ |
| `clips/` (Wan 2.2) | S04, S12, S13, S14, S15 รวม 5 คลิป |
| ไม่ต้องสร้างภาพ | S09, S16a, S16b (ภาพ S02), S15 (ภาพ S01), S10, S17, S19 (การ์ด) |
| `vo/` | 01.wav ถึง 39.wav |
| `audio/` | music.wav, ambience.wav (ยาว 71.2 วินาที เงียบสนิท 45.2–46.0) |

เรนเดอร์ด้วย `python3 ai-drama/tools/render_scene.py ai-drama/scene03/scene.json` ช็อตที่ยังไม่มีไฟล์จะขึ้นภาพแทนชั่วคราว
