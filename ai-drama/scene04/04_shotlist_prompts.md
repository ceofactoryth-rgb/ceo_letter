# 04 — พรอมต์รายช็อต scene04 สำหรับ Nano Banana และ Wan 2.2 (Opus)

- **ภาพนิ่ง:** Nano Banana Pro ในแอป Gemini (ผู้ใช้ทำเอง) หรือ Clip Bot (ประกอบภาพอ้างอิงที่อนุมัติแล้ว + SDXL img2img) ใช้พรอมต์อังกฤษชุดเดียวกัน
- **คลิป:** Wan 2.2 image-to-video ในเครื่อง เฉพาะช็อต 🎬 (5 ช็อต) Wan ไม่ถนัดกล้องเคลื่อน การเดิน และรายละเอียดเล็ก จึงสั่งท่าเดียวเบาๆ กล้องนิ่ง
- **ตัวเรนเดอร์:** วาดป้ายชื่อ ตัวหนังสือบนจอ นาฬิกา การ์ด ซับ เอฟเฟกต์ แล้วตัดต่อ

ป้าย: 🖼 ภาพนิ่ง (ตัวเรนเดอร์เคลื่อนกล้องให้) / 🎬 ภาพนิ่งแล้วทำคลิปใน Wan / 🃏 การ์ดที่ตัวเรนเดอร์วาด

**ข้อบังคับทุกภาพ:** ไม่มีตัวอักษรหรือตัวเลข (NO-TEXT, SCREEN) / ไม่มีหน้าคนในแถบ 58–68% ของความสูง (FRAME) / ไม่มีชื่อโรงพยาบาล ยา หรือยี่ห้อ และลุงสมไม่ปรากฏ (SAFE)

---

## การตั้งค่า

### ภาพนิ่ง

- ตั้งค่า Nano Banana และวิธีทำงาน 3 ข้อเหมือน scene01/04
- แยก 2 แชต: **ครัวแม่** (style anchor = S02) และ **ห้องใบเตย** (style anchor = S03) ทำสองภาพนี้ก่อน
- **Clip Bot:** ประกอบภาพอ้างอิงตามลำดับ Image 1, 2, … แล้ว img2img ด้วยพรอมต์เดียวกัน ช่อง negative ของ SDXL: `text, letters, numbers, watermark, logo, 3d, photorealistic, mouth, drooping face, falling, hospital, ambulance, uniform, extra people`

### Wan 2.2 (Image to Video)

- เฟรมเริ่ม `shots/<ID>.png` แนวตั้ง 9:16 (720×1280 หรือ 480×832) ความยาวค่าตั้งต้น (ราว 5 วินาที) ตัวเรนเดอร์ครอป ตัด และบีบให้พอดีช็อตตามที่ตั้งใน scene.json แล้ว
- พรอมต์ต่อท้ายด้วย KLING-STYLE ช่อง Negative ใช้ KLING-NEG และคำเพิ่มของแต่ละช็อต บันทึกเป็น `clips/<ID>.mp4`

### ตัวหนังสือที่ตัวเรนเดอร์วาดทับ (`overlays`)

- `at` ใน scene.json ประมาณจากคำบรรยายช็อต **เมื่อได้ภาพจริง Clip Bot ปรับ `at` (และ `size`) ให้ตรงจอหรือหัวตัวละคร** ถ้าจอสว่างจนตัวขาวอ่านยาก ใส่ `"box": true`
- overlay ไม่ขยับตามกล้องหรือคลิป ช็อตที่มีตัวหนังสือบนจอ (S01, S11, S14) จึงเป็นภาพนิ่ง S01 ดันกล้อง 5% ตัวหนังสือเลื่อนราว 1% ถ้าหลุดจอให้ใช้ `static`

---

## บล็อกที่ใช้ซ้ำ

**STYLE, FRAME, KEEP, NO-TEXT, KLING-STYLE, KLING-NEG:** ใช้บล็อกเดียวกับ scene01/04 ตรงตัว
**BAITOEY, MOM:** ใช้คำอธิบายตัวละครเดียวกับ scene01/04 (ตอนนี้ไม่ใช้ UNCLE SOM)

**SCREEN** (ทุกภาพที่เห็นจอโทรศัพท์หรือแล็ปท็อป)
```
Every phone screen is a plain, softly glowing dark blue-grey field (#22364A) with no text, numbers, icons, clock, app grid or interface of any kind. Laptop screens, if visible, are plain pale-blue glowing fields with no content.
```
ข้อยกเว้นเดียว: ปุ่มกลมสีแดงไม่มีไอคอนบนจอใน S11 (อยู่ในพรอมต์ S11)

**SAFE** (ทุกภาพที่มีแม่ และทุกภาพฝั่งครัว)
```
MOM is calm and unaware of anything wrong, upright or relaxed, her simple face exactly as in the character sheet (two dot eyes, no mouth, symmetrical). Never show her falling, slumping, lying down, in pain, or with a drooping or distorted face. Only BAITOEY or MOM may appear: no other people, no paramedics, no ambulance, no hospital, no medicine, no brand names or logos.
```
ความกลัวมาจากมือแม่ที่ขอบโต๊ะ เสียงที่ช้าลง และนาฬิกาเท่านั้น ตอนจบไม่เห็นเจ้าหน้าที่หรือรถ มีแค่แสงแดงสลับฟ้าผ่านหน้าต่าง

---

## ขั้น 0 — ภาพอ้างอิง

ใช้ซ้ำจาก scene01: `../scene01/refs/baitoey_sheet.png`, `mom_sheet.png`, `living_master.png` ภาพใหม่บันทึกใน `scene04/refs/`

**`refs/kitchen_evening.png`** · 9:16 · Image 1 = `../scene01/refs/living_master.png` (ลีลาภาพเท่านั้น)

ใช้คำอธิบายครัวจาก scene01/04 ช็อต S04 (scene01 ไม่มีภาพครัวใน refs) ถ้ามี `../scene01/shots/S04.png` ที่อนุมัติแล้ว แนบเป็น Image 2 แล้วเติม "Same kitchen as Image 2." ตัดนาฬิกาแขวนออก เพราะเข็มจะขัดกับ 16:00 และ 17:34 (เสียงติ๊กอยู่ในเสียงประกอบ)
```
STYLE. Image 1 is an art-style reference only, not its layout or colours. Vertical 9:16. A wide establishing view of a small Thai home kitchen in the early evening, warm orange light (#E7A35A): a wooden table with a rice cooker and a thermos, rattan baskets on shelves, a red-and-cream checkered tablecloth (#8E2B2B, #F3E6C9), a simple wooden chair beside the table, cream floor tiles. A window on the back wall at the upper left shows a deep blue dusk sky (#1B2440). A broom leans against the wall on the right. On the floor beside the left table leg: a few small clear glass shards (#E8EEF0) and a small light-brown tea puddle. No wall clock. No people. NO-TEXT
```

**`refs/living_evening.png`** · 9:16 · Image 1 = `../scene01/refs/living_master.png` (ผังห้อง)
```
STYLE. Vertical 9:16. The same room, layout and camera position as Image 1, but in the early evening with the lights on and a completely dry floor: cream-beige walls (#CFC4AE), dry light-grey floor tiles (#B8B5AD), the small old refrigerator and the stack of cardboard boxes against the left wall, the front door on the far wall with a small brass wall hook beside it holding a car key, soft amber window light (#E7A35A) coming in beside the door, the warm ceiling bulb on. In the middle of the room: a small low sofa in muted teal (#4F7F86) with a throw cushion, facing a low wooden coffee table with a laptop on it. No power strip on the floor. No people. NO-TEXT
```

**`refs/props_sheet.png`** · 16:9 · Image 1 = `../scene01/refs/baitoey_sheet.png` · พร็อพใหม่: โทรศัพท์เครื่องที่สอง (เทาเข้ม ไม่มีเคส) และกุญแจรถบนตะขอ
```
STYLE. A prop reference sheet on a plain warm cream background (#F3E6C9), four objects evenly spaced at the same scale, even soft lighting: (1) BAITOEY's smartphone in a thin yellow case (#F2C14E) as in Image 1, front view; (2) the same yellow phone from the back; (3) a second smartphone, dark grey (#3A3F4B) with no case, front view; (4) a car key with a small black fob on a metal ring, hanging from a small brass wall hook. Both phone screens are plain and dark. Landscape 16:9. NO-TEXT
```

> ตรวจก่อนไปต่อ: ห้องใบเตยต้องเป็นห้องเดียวกับ scene01 แต่พื้นแห้งไฟเปิด ครัวต้องมีหน้าต่างซ้ายบนและไม้กวาดทางขวา (S12, S18, S20 ใช้)

---

## ขั้น 1–2 — รายช็อต

แทนคำว่า STYLE, FRAME, KEEP, NO-TEXT, SCREEN, SAFE และ KLING-STYLE ด้วยบล็อกเต็ม

### ช่วง 1 — ฮุก

#### S01 · 0.0–2.2 · 🖼 (ดันกล้องเข้าช้าๆ หาจอ)
Image 1 = `refs/living_evening.png`, Image 2 = `refs/props_sheet.png`
```
STYLE. Image 1 is the living room, Image 2 shows the props. A straight top-down view onto the low wooden coffee table from Image 1. BAITOEY's phone with the yellow case lies face-up in the upper half of the frame, its screen centred at about 50% from the left and 27% from the top, the phone about one third of the frame wide; the screen is lit. Beside it the dark grey phone with no case lies face-down, and the edge of the laptop enters from the bottom. A warm amber stripe of window light (#E7A35A) across one corner of the table. No people, no hands. SCREEN FRAME NO-TEXT
```
ตัวเรนเดอร์วาดบนจอ: "17:20" ตัวเล็ก (0.5, 0.175), "แม่" ตัวใหญ่ (0.5, 0.265), "สายเรียกเข้า" ตัวเล็ก (0.5, 0.325)

#### S02 · 2.2–5.9 · 🖼 (ดันกล้องเข้าช้ามาก) style anchor ฝั่งครัว
Image 1 = `../scene01/refs/mom_sheet.png`, Image 2 = `refs/kitchen_evening.png`
```
STYLE. Image 1 is MOM, Image 2 is her kitchen. A medium-wide shot at eye level, framed from just above her head down to the floor: MOM stands beside the wooden table with the checkered tablecloth, holding her old phone to her right ear; her left arm hangs still at her side. Her head is at about 55% from the left and 20% from the top. Calm, ordinary, chatting. In the lower-left corner, on the floor beside a table leg, the few small glass shards and the tea puddle from Image 2, small and not emphasised. Warm early-evening orange light. KEEP SAFE FRAME NO-TEXT
```
ตัวเรนเดอร์: ป้าย "แม่" ที่ (0.55, 0.11) และ `caption_shade`

### ช่วง 2 — ปูเรื่อง

#### S03 · 5.9–10.0 · 🖼 (กล้องนิ่ง) style anchor ฝั่งห้อง
Image 1 = `../scene01/refs/baitoey_sheet.png`, Image 2 = `refs/living_evening.png`, Image 3 = `refs/props_sheet.png`
```
STYLE. Image 1 is BAITOEY, Image 2 is the living room, Image 3 shows the props. A medium-wide shot from a corner of the room, slightly diagonal: BAITOEY sits cross-legged on the teal sofa, the yellow phone at her left ear, typing on the laptop on her lap with her right hand. Her head is at about 42% from the left and 27% from the top. On the coffee table in front of her lies the dark grey phone. In the background by the front door, the car key hangs on its wall hook, small and not emphasised. Lights on, dry floor, warm window light. KEEP SCREEN FRAME NO-TEXT
```
ตัวเรนเดอร์: ป้าย "ใบเตย" ที่ (0.42, 0.18)

#### S04 · 10.0–14.45 · 🖼 (ดันกล้องเข้าช้าๆ) ช็อตเบาะแส ใช้ซ้ำใน S13 และ S17
Image 1 = `refs/kitchen_evening.png`, Image 2 = `../scene01/refs/mom_sheet.png`, Image 3 = `shots/S02.png`

ต้องอ่านรู้เรื่องได้เอง และเว้น **1/3 บนให้มืดและว่าง** สำหรับนาฬิกาใหญ่ของ S13 (กล่องราว x 0.27–0.73, y 0.19–0.31)
```
STYLE. Image 1 is the kitchen, Image 2 is MOM (only her sarong, feet and hand are seen), Image 3 is the art-style reference. A low, floor-level close-up beside the wooden table leg. In the lower part of the frame, about 68–92% from the top: four or five small broken pieces of a clear tea glass (#E8EEF0) and a light-brown tea puddle on the floor tiles, catching small orange highlights. At the right edge of the frame, softly out of focus: MOM's bare feet just behind the shards, her dark sarong (#4A3A34) rising up the right edge, and her left hand hanging still at her side at about 40% from the top. Keep her inside the right quarter of the frame; no face, nothing above her waist. The upper third of the frame, left and centre, is calm, dark and empty: the shadowy underside of the table and a dim wall, out of focus, with no bright spots and no objects. Quiet and ordinary, nothing dramatic. SAFE FRAME NO-TEXT
```
ตัวเรนเดอร์: `caption_shade` ไม่มีกราฟิกเน้นใดๆ

#### S05 · 14.45–19.55 · 🖼 (ถอยกล้องออกช้าๆ)
Image 1 = `../scene01/refs/baitoey_sheet.png`, Image 2 = `shots/S03.png`
```
STYLE. Image 1 is BAITOEY, Image 2 is the same room and art style. A side view, half-body: BAITOEY on the teal sofa, the phone at her ear, eyes on the laptop on her lap; the laptop's pale blue glow lights her cheek, warm amber window light behind her. Her head is at about 40% from the left and 24% from the top; the laptop and her hands are in the lower half. Relaxed, half-listening. Leave room around her for a slow pull-back. KEEP SCREEN FRAME NO-TEXT
```
ตัวเรนเดอร์: `pull_out` ภาพเต็มคือเฟรมสุดท้าย ไม่ซอยช็อต (03)

### ช่วง 3 — ไต่ระดับ

#### S06 · 19.55–23.5 · 🎬 (นิ้วคลาย)
Image 1 = `../scene01/refs/mom_sheet.png`, Image 2 = `shots/S02.png`
```
STYLE. Image 1 is MOM (only her hand and sleeve are seen), Image 2 is the kitchen and art style. A close-up from the side of the wooden table edge with the red-and-cream checkered tablecloth: MOM's left hand grips the table edge, fingers curled over it, at about 40–55% from the top. Behind, softly blurred: the rice cooker and the thermos. No face. Warm orange light. SAFE FRAME NO-TEXT
```
**Wan**
```
The fingers of the hand on the table edge very slowly loosen, one by one, until only the fingertips rest on the edge. Nothing else moves. Static camera. KLING-STYLE
```
Negative เพิ่ม: `hand falling, arm dropping, trembling, shaking, face, body falling`
ตัวเรนเดอร์: `clip_fit: fit` และ `caption_shade`

#### S07 · 23.5–27.95 · 🎬 (หยุดนิ่ง) ภาพนี้เป็นพื้นหลังการ์ด 1 ด้วย
Image 1 = `../scene01/refs/baitoey_sheet.png`, Image 2 = `shots/S03.png`
```
STYLE. Image 1 is BAITOEY, Image 2 is the same room and art style. A frontal half-body shot of BAITOEY on the sofa, the yellow phone at her left ear, her right hand resting on the laptop keyboard on her lap; her head tilted a little, shoulders loose, mid soft laugh. Her head is centred at about 22% from the top. Warm room, a little dimmer behind her. KEEP SCREEN FRAME NO-TEXT
```
**Wan**
```
The young woman slowly straightens her back and lifts her right hand off the laptop, then stays completely still, looking straight ahead. Static camera. KLING-STYLE
```
Negative เพิ่ม: `talking, standing up, walking, phone leaving her ear`
ตัวเรนเดอร์ใช้ 3.9 วินาทีแรกของคลิป ถ้าจังหวะหยุดช้ากว่า 23.8 มาก ใส่ `clip_speed` 1.3

#### S08 · 27.95–31.35 · 🃏 การ์ด 1 B.E.F.A.S.T.
พื้นหลัง S07 เบลอ แถว S และ A เน้นขึ้นที่ +0.3 และ +1.0 วินาที ตามซับ #15

#### S09 · 31.35–33.3 · 🎬 (คว้ากุญแจ)
Image 1 = `../scene01/refs/baitoey_sheet.png`, Image 2 = `refs/living_evening.png`, Image 3 = `refs/props_sheet.png`
```
STYLE. Image 1 is BAITOEY, Image 2 is the room, Image 3 shows the car key. A close-up beside the front door: the car key with its small black fob hangs on the brass wall hook at about 40% from the top, and BAITOEY's right hand reaches in, fingers just about to close around it. At the left edge of the frame, cut off: her shoulder, her black hair and the yellow phone at her ear, no full face. Warm amber evening light. KEEP FRAME NO-TEXT
```
**Wan**
```
The hand closes around the car key and pulls it off the hook in one quick motion; the key ring swings. Static camera. KLING-STYLE
```
Negative เพิ่ม: `walking, door opening, face, extra hands`
ตัวเรนเดอร์: `clip_fit: fit` (บีบทั้งคลิปเหลือ 1.9 วินาที ได้จังหวะเร็วตามบท) ภาพนิ่งสำรองใช้ `shake`

### ช่วง 4 — หันเห

#### S10 · 33.3–36.6 · 🖼 (กล้องนิ่ง)
Image 1 = `../scene01/refs/mom_sheet.png`, Image 2 = `shots/S02.png`
```
STYLE. Image 1 is MOM, Image 2 is the kitchen and art style. A half-body shot from behind and to her right side: MOM's permed hair, her shoulder and the old phone at her right ear; she stands up straight, head lifted a little, and her left hand lies flat on the checkered tablecloth. Her head is at about 50% from the left and 25% from the top. The orange light is a little warmer and brighter than before. Relieved, at ease. KEEP SAFE FRAME NO-TEXT
```
ตัวเรนเดอร์: `caption_shade`

#### S11 · 36.6–40.2 · 🖼 (กล้องนิ่ง) ข้อยกเว้นของ SCREEN: ปุ่มแดงอยู่ในภาพ
Image 1 = `../scene01/refs/baitoey_sheet.png`, Image 2 = `refs/props_sheet.png`, Image 3 = `shots/S03.png`
```
STYLE. Image 1 is BAITOEY (hands, skin tone, mint sleeve), Image 2 shows the yellow phone, Image 3 is the room and art style. A close-up: BAITOEY's left hand holds the yellow phone upright with its screen facing the camera; the screen fills the upper half of the frame, centred, from about 8% to 52% from the top. The screen is a plain glowing dark blue-grey field; the only thing on it is one plain round red button (#D64545) near its bottom edge, with no icon or symbol. Her thumb hovers just above the red button without touching it. In the bottom-right corner, her right hand hangs with the car key ring hooked on one finger. Soft blur of the room behind. FRAME NO-TEXT
```
ตัวเรนเดอร์วาด "แม่" (0.5, 0.15) และ "17:34" ตัวใหญ่ (0.5, 0.25) เฉพาะครึ่งบนของจอ ไม่ทับปุ่มกับนิ้วโป้ง (ระดับเดียวกับนาฬิกาใน S13)

#### S12 · 40.2–42.65 · 🎬 (เอื้อมหาไม้กวาด แล้วภาพค้าง)
Image 1 = `../scene01/refs/mom_sheet.png`, Image 2 = `refs/kitchen_evening.png`, Image 3 = `shots/S02.png`
```
STYLE. Image 1 is MOM, Image 2 is the kitchen, Image 3 is the art-style reference. A medium shot from behind MOM: she stands with her back to the camera, her left arm close to her side, her right hand starting to reach toward the broom leaning against the wall on the right. The back of her head is at about 45% from the left and 22% from the top. At the bottom of the frame, on the floor, the same small glass shards and tea puddle. No face. Warm orange light. KEEP SAFE FRAME NO-TEXT
```
**Wan**
```
The woman slowly reaches her right hand toward the broom leaning on the wall. Her left arm stays still at her side. Static camera. KLING-STYLE
```
Negative เพิ่ม: `turning around, face, stumbling, falling, walking`
ตัวเรนเดอร์: ภาพค้างที่ 39.6 กลางท่าเอื้อม (`clip_speed` 1.5 ให้ท่าเริ่มก่อนค้าง) แล้วเงียบสนิทถึง 40.4

### ช่วง 5 — หักมุม

#### S13 · 42.65–48.15 · 🖼 ใช้ภาพ S04 (ไม่ต้องสร้างภาพ)
ตัวเรนเดอร์ทำทั้งหมด: แฟลชขาว, ภาพ S04 ย้อมเย็น (`tint`) ขอบมืด (`edge` สีดำ), `tilt_down_push` ดันเข้าหาเศษแก้ว และนาฬิกาใหญ่ที่ (0.5, 0.25) แสดง 17:34 แล้วหมุนย้อนช่วง 42.4–43.4 (เป็นสีเหลืองระหว่างหมุน) ไปค้างที่ 16:00 ถ้านาฬิกาทับมือแม่ในภาพจริง ขยับ `at` แนวตั้งในช่วง 0.22–0.28

### ช่วง 6 — บทเรียน

#### S14 · 48.15–50.2 · 🖼 (กล้องนิ่ง)
Image 1 = `refs/props_sheet.png`, Image 2 = `../scene01/refs/baitoey_sheet.png`, Image 3 = `shots/S01.png`
```
STYLE. Image 1 shows the props, Image 2 is BAITOEY (hands, skin tone, mint sleeve), Image 3 is the same coffee table and art style. A close-up from above at an angle onto the coffee table: the car key lies on the wood beside the laptop, just put down, at about 30% from the left and 80% from the top. BAITOEY's right hand lifts the dark grey phone with no case, its screen lit and facing the camera, centred at about 55% from the left and 36% from the top. At the top edge of the frame her left hand still holds the yellow phone, its screen lit too: the call is still on. SCREEN FRAME NO-TEXT
```
ตัวเรนเดอร์วาด "1669" บนจอเครื่องสีเทาที่ (0.55, 0.34) ตั้งแต่ +0.3 วินาที (หลังเสียงกุญแจ)

#### S15 · 50.2–54.15 · 🖼 (ดันกล้องเข้าช้าๆ) ภาพนี้เป็นพื้นหลังการ์ด 2 ด้วย
Image 1 = `../scene01/refs/baitoey_sheet.png`, Image 2 = `refs/props_sheet.png`, Image 3 = `shots/S03.png`
```
STYLE. Image 1 is BAITOEY, Image 2 shows the props, Image 3 is the room and art style. A frontal half-body shot: BAITOEY stands in the middle of the living room, the dark grey phone at her right ear, and in her left hand the yellow phone held at chest level with its screen lit, on speaker. Her head is centred at about 20% from the top. Still, focused, calm. Behind her, softly blurred, the car key lies on the coffee table. KEEP SCREEN FRAME NO-TEXT
```

#### S16 · 54.15–60.35 · 🃏 การ์ด 2 (4 ชั่วโมง 30 นาที)
พื้นหลังคือ S15 เบลอ แถบสีแดงหนึ่งแถบ ไม่มีป้ายและตัวเลข วิ่งราว 4.5 วินาทีจนเต็ม ไม่ซอยช็อต

#### S17 · 60.35–62.35 · 🖼 ใช้ภาพ S04 (ไม่ต้องสร้างภาพ)
ตัวเรนเดอร์: `image_from: S04` โทนส้มตามเดิม กล้องนิ่ง นาฬิกา 16:00 ขนาด 0.09 ค้างนิ่งที่ (0.5, 0.24) และ `caption_shade`

#### S18 · 62.35–65.85 · 🖼 (ดันกล้องเข้าช้าๆ) องค์ประกอบเดียวกับ S20 และเป็นพื้นหลังการ์ด 3
Image 1 = `../scene01/refs/mom_sheet.png`, Image 2 = `refs/kitchen_evening.png`, Image 3 = `shots/S02.png`
```
STYLE. Image 1 is MOM, Image 2 is the kitchen, Image 3 is the art-style reference. A medium-wide shot of the kitchen: MOM sits upright on the wooden chair beside the table, the phone at her right ear, her left hand resting on her lap, looking fine and calm. Her head is at about 60% from the left and 27% from the top, turned slightly toward the window. The kitchen window is on the back wall at the upper left (about 8–42% from the left and 10–38% from the top), dusk outside turning dark blue. The broom still leans against the wall, unused; the small glass shards are still on the floor. Warm orange light. KEEP SAFE FRAME NO-TEXT
```
ตัวเรนเดอร์: `caption_shade`

#### S19 · 65.85–69.95 · 🃏 การ์ด 3 (37,947 คน)
พื้นหลังคือ S18 เบลอ ตัวเลขนับขึ้นจาก 0 (`count_up`)

### ช่วง 7 — ปิดท้าย

#### S20 · 69.95–73.95 · 🎬 (แสงกวาดผ่านหน้าต่าง ตัวเรนเดอร์จางดำท้ายช็อต)
**Nano Banana (ไม่บังคับ → `shots/S20.png`)** แก้จากภาพ S18 ในแชตเดิม ถ้าข้าม ตัวเรนเดอร์ใช้ S18 แทน (`image_from`)
```
Edit this image: the sky outside the window is now fully dark blue, and MOM has turned her head toward the window, still sitting calmly with the phone at her ear. No people and no vehicle outside. Keep everything else exactly the same. NO-TEXT
```
**Wan** · เฟรมเริ่ม `shots/S20.png` (หรือ `shots/S18.png`)
```
Soft red and blue light from outside slowly sweeps in through the window, across the back wall, the table and the woman's shoulder. She stays seated, calm and still, holding the phone. Static camera. KLING-STYLE
```
Negative เพิ่ม: `ambulance, vehicle, people, paramedics, uniform, strobe, fast flashing, face changing`
ตัวเรนเดอร์: `wash` แดงสลับฟ้าในกรอบฝั่งหน้าต่าง [0, 0, 0.72, 0.6] ถอยกล้องออก (เฉพาะภาพนิ่ง) และจางดำท้ายช็อต ถ้าคลิปมีแสงแดงฟ้าชัดอยู่แล้ว ลด `alpha` ของ wash เหลือราว 0.15 หรือลบออก

---

## สรุปไฟล์ที่ต้องได้

| โฟลเดอร์ | ไฟล์ |
|---|---|
| `refs/` (ใหม่) | kitchen_evening, living_evening, props_sheet |
| `../scene01/refs/` (ใช้ซ้ำ) | baitoey_sheet, mom_sheet, living_master |
| `shots/` | S01, S02, S03, S04, S05, S06, S07, S09, S10, S11, S12, S14, S15, S18, S20 (ไม่บังคับ แก้จาก S18) รวม 15 ภาพ |
| `clips/` (Wan 2.2) | S06, S07, S09, S12, S20 รวม 5 คลิป |
| ไม่ต้องสร้างภาพ | S08, S16, S19 (การ์ด) และ S13, S17 (ใช้ภาพ S04) |

วางไฟล์ครบแล้วสั่ง `python3 ai-drama/tools/render_scene.py ai-drama/scene04/scene.json` ช็อตไหนยังไม่มีไฟล์ ตัวเรนเดอร์ใช้ภาพแทนชั่วคราว ส่งเป็นชุดๆ ได้

## เสียง

**เสียงพากย์:** บทจาก `02_fable_script.md` ส่วน D ทำ **1 ไฟล์ต่อ 1 แถวซับ** ชื่อ `vo/01.wav` ถึง `vo/38.wav` ตัวเรนเดอร์วางแต่ละไฟล์ที่เวลาเริ่มของแถวนั้นเอง
- ไฟล์ต้องไม่ยาวเกินช่วงของแถว เพราะตัวเรนเดอร์ไม่ตัดให้ โดยเฉพาะ `vo/22.wav` (40.2–41.85) ต้องจบเป๊ะ ไม่มีหางเสียง
- #38 แก้ตาม 03: "(เบาลง อุ่น ทิ้งท้าย) กดติดตาม… แล้วโทรหาแม่บ้าง"
- อ่านตัวเลข: #29 "หนึ่งหกหกเก้า", #31 "สี่ชั่วโมงสามสิบนาที", #36 "สามหมื่นเจ็ดพันเก้าร้อยสี่สิบเจ็ดคน"

**การคัดเสียง (จากบท):** ผู้บรรยายชาย ทุ้ม นิ่ง ช้า / ใบเตยหญิง 24 ปี เสียงใส เหนื่อยๆ / แม่หญิง 52 ปี เสียงอุ่น พูดตรง ไม่รู้ตัวว่าผิดปกติ
- แม่ #12 และ #14 พูดช้า เว้นตามจุด "…" เสียงเบาลง (#14 ช้ากว่า) **ห้ามล้อเลียน ห้ามทำเสียงเจ็บปวด** ถ้า TTS ทำไม่ได้ ให้พากย์ปกติแล้วยืดด้วย `atempo=0.8` แต่ต้องจบภายใน 2.2 วินาที
- ฟิลเตอร์ลำโพงโทรศัพท์ (เช่น `highpass=f=300,lowpass=f=3400`) ใช้กับ #5, #14, #21 และ "หนูอยู่นี่แม่" ส่วน #6 และ #22 ไม่ใส่ตามบท

**เสียงที่ไม่มีแถวซับ** วางผ่าน `vo/` ไม่ได้ ให้ผสมลงใน `audio/ambience.wav`: ใบเตยถอนหายใจโล่งที่ 36.6 (ใต้ #20) และใบเตย **"หนูอยู่นี่แม่"** ที่ 71.75 ผ่านลำโพงโทรศัพท์ เบามาก ใต้ #38 (ไฟล์อยู่ใน extras_02-04.zip ที่ Opus ทำให้แล้ว)

**เสียงประกอบ** (`audio/ambience.wav` และ `audio/music.wav` ยาวเต็ม 73.55 วินาที (เวลาในตารางเป็นไทม์ไลน์ใหม่หลัง retime))

| เวลา | เสียง |
|---|---|
| 0.0–2.2 | โทรศัพท์สั่นบนโต๊ะไม้ 2 ครั้ง ดนตรีลากต่ำจางเข้า |
| 2.2–5.9 | ดนตรีกระแทกเบาๆ พร้อมกล่องแดง ครัวเงียบ เสียงรอสายในหูแม่ |
| 5.9–10 | ห้องเงียบ พัดลมเบาๆ |
| **10–41.85** | **นาฬิกาแขวนติ๊กต่อเนื่อง S04–S12 (ข้ามช็อตฝั่งห้องด้วย) ดังขึ้นเล็กน้อยตั้งแต่ 19.55** |
| 14.45–25.4 | พิมพ์คีย์บอร์ดเบาๆ หยุดที่ 25.4 ดนตรีโน้ตเดียวอุ่นๆ เริ่มหม่นที่ 19.55 |
| 27.95, 54.15, 65.85 | ติ๊กเบาๆ ตอนการ์ดขึ้น |
| 31.35 | กุญแจ "กริ๊ง" เท้าเดินเร็ว ดนตรีเร่งหนึ่งจังหวะ |
| 33.3–41.85 | ดนตรีคลายจนเงียบตั้งแต่ 36.6 |
| **41.85–42.65** | **เงียบสนิททุกแทร็ก** (ตัวเรนเดอร์ปิดเสียงให้เองด้วย `audio.silence`) |
| 42.65–45.65 | ฟึ่บพร้อมแฟลช นาฬิกาติ๊กทีเดียว แล้ว**เสียงกรอย้อน** 44.65–45.65 |
| **45.65** | **แก้วแตก 1 ครั้ง** ดนตรีกระแทกต่ำ |
| 48.35 | กุญแจวางบนไม้ "แก๊ก" เสียงกดโทรออก ดนตรีกลับมามั่นคง |
| 50.2–62.35 | แม่หายใจเบาๆ ปกติจากลำโพงเครื่องเหลือง แล้วนาฬิกาเดินเบาๆ ใต้ดนตรี |
| 62.35–69.95 | ครัวเงียบ เสียงใบเตยคุยเบาๆ ผ่านโทรศัพท์ ฟังไม่เป็นคำ ดนตรีโน้ตเดียว |
| **69.95–72.55** | **ไซเรนไกลๆ เข้ามาใกล้แล้วหยุด** ประตูรถปิดนอกบ้านราว 72.55 |
| 73.25–73.55 | ดนตรีจบโน้ตค้าง จางพร้อมภาพ |
