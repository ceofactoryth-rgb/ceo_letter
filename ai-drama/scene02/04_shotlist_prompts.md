# 04 — พรอมต์รายช็อต scene02 สำหรับ Nano Banana และ Wan 2.2 (Opus)

- **ภาพนิ่ง:** Nano Banana Pro ในแอป Gemini หรือ Clip Bot (ประกอบภาพอ้างอิงที่อนุมัติแล้ว แล้วทำ img2img ด้วย SDXL)
- **วิดีโอ:** Wan 2.2 image-to-video ในเครื่อง เฉพาะช็อต 🎬
- **ตัวเรนเดอร์:** วาดป้ายชื่อ การ์ด ซับ แฟลชขาว ขอบแดงเลือดหมู แสงจอโทรศัพท์ และตัดต่อ

🖼 = ภาพนิ่ง ตัวเรนเดอร์เคลื่อนกล้องให้ | 🎬 = ภาพนิ่งแล้วทำคลิปใน Wan | 🃏 = การ์ดที่ตัวเรนเดอร์วาด · รวม 22 ช็อต ภาพ AI 18 ภาพ (🎬 6) การ์ด 3 ใบ มาสเตอร์ใหม่ 2 ภาพ

---

## การตั้งค่า

- **Nano Banana:** ใช้การตั้งค่าเดียวกับ scene01/04
- **Clip Bot:** ใช้ภาพอ้างอิงลำดับเดียวกัน แต่ SDXL ไม่เข้าใจ "Image 1: …" และประโยคปฏิเสธ ให้ตัดออก แล้วย้ายข้อห้ามใน NO-TEXT, SAFE, HANDS-OFF ไปช่อง negative
- **ลำดับการทำ:** ขั้น 0 → S06 (ภาพอ้างอิงลีลากลางคืนนอกบ้าน) → S07 (กลางคืนในบ้าน) → S02 (ตอนเช้า) → S03 → ช็อตที่เหลือ

**Wan 2.2** ทำกล้องเคลื่อน ท่าเดิน และรายละเอียดเล็กแล้วภาพจะเพี้ยน จึงมี 🎬 แค่ 6 ช็อต ทุกช็อตมีท่าทางเดียวและกล้องนิ่ง
- เฟรมเริ่มคือ `shots/<ID>.png` ไม่ใช้เฟรมจบ ขนาด 9:16 (480×832 สำหรับร่าง 720×1280 สำหรับงานจริง) ความยาวตามค่ามาตรฐานราว 5 วินาที บันทึกเป็น `clips/<ID>.mp4`
- ต่อท้ายพรอมต์ด้วย KLING-STYLE ส่วนช่อง negative ใส่ KLING-NEG กับคำเพิ่มรายช็อต
- ถ้าเปลี่ยน seed 2–3 ครั้งแล้วยังเพี้ยน ให้ลบคลิป ตัวเรนเดอร์จะใช้ภาพนิ่งกับ `move` ใน scene.json แทน

---

## บล็อกที่ใช้ซ้ำ

**STYLE, FRAME, KEEP, NO-TEXT, KLING-STYLE, KLING-NEG:** ใช้บล็อกเดียวกับ scene01/04 บล็อกด้านล่างเป็นของ scene02 ตอนใช้งานให้แทนชื่อบล็อกด้วยข้อความเต็ม

**NIGHT-LIGHT** (ในบ้านตอนกลางคืน)
```
Night. Every lamp in the house is OFF: no lit bulb, lamp, screen or appliance light indoors. The only light is orange sodium street light (#E8913A) spilling in through the open front door; the rest is deep navy shadow (#1B2440). A very faint pale yellow-green haze (#D9E3A6, low opacity) hugs the floor.
```
**MORNING** (ฉากย้อนตอนเช้า)
```
Morning. Soft warm cream daylight (#F3E6C9) through the window; every ceiling lamp is off. Calm and ordinary.
```
**SAFE** (ทุกภาพ)
```
No flame, fire, sparks, smoke plume, explosion, injury or fallen person anywhere; the stove burners are unlit.
```
**HANDS-OFF** (ภาพในบ้านที่มีใบเตย)
```
BAITOEY does not touch any light switch and does not hold or touch her phone.
```
**LIVING** (ใช้คู่กับ `../scene01/refs/living_master.png` ซึ่งไฟติดและมีปลั๊กพ่วงบนพื้น บล็อกนี้แก้ให้แล้ว)
```
The room from the living-room reference: cream-beige walls (#CFC4AE), grey-teal floor tiles, the old fridge and stacked boxes on the left, the wooden staircase on the right, the front door on the far wall. In this episode the floor is completely DRY, the ceiling bulb is OFF, there is no power strip, a plain white switch plate (#E9E6DA) is on the wall just right of the door frame at hand height, and a small window is on the front wall left of the door.
```
**ALLEY** (คำบรรยายซอยของ scene01 แบบแห้ง สีไฟตามผลตรวจข้อ 10)
```
A quiet narrow Thai soi between two-storey row-houses. DRY dark asphalt (#2B3140), no water, no rain; deep navy sky (#1B2440), pale grey mist. One street lamp gives orange sodium light (#E8913A). BAITOEY's house is on the right, dark, with a front door and a ground-floor window. Across the soi, UNCLE SOM's window glows soft warm white (#F1EBD3). A few motorbikes under a shed.
```
**SOM-02** (แทนคำว่า warm beam ของล็อกเดิมตามผลตรวจข้อ 11)
```
UNCLE SOM exactly as in his sheet, except: his torch flashlight is switched off, hanging at his belt (tucked into the sarong knot), with no beam or glow; he wears dark rubber flip-flops.
```

**ตัวละคร:** ใช้ BAITOEY, MOM และ UNCLE SOM จาก scene01/04 ลุงสมต้องต่อด้วย SOM-02 เสมอ ใบเตยใส่ชุดเดิม และเพิ่มของประกอบหนึ่งชิ้นคือ `a plain canvas tote bag (#D8CBB0) with no print`

**ตรวจทุกภาพก่อนใช้:** ไม่มีตัวอักษรหรือตัวเลข (ฝาสวิตช์ จอ ถังแก๊ส หน้าปัดนาฬิกาต้องเรียบ) · ไม่มีหน้าคนในแถบ 58–68% · ในบ้านตอนกลางคืนไม่มีไฟดวงไหนติด · ไม่มีเปลวไฟ ระเบิด หรือคนเจ็บ · ใบเตยไม่แตะสวิตช์หรือโทรศัพท์ในบ้าน และใน S12 ต้องเห็นช่องว่างราว 1 ซม. ระหว่างนิ้วกับฝาสวิตช์ · ไฟฉายลุงสมดับ

---

## ขั้น 0 — ภาพมาสเตอร์ (บันทึกใน `scene02/refs/`)

**`refs/kitchen_bt_master.png`** · 9:16 · ฉากใหม่ ทำภาพกลางวัน (ภาพกลางคืนได้จากการแก้ภาพใน S13)
```
STYLE. Vertical 9:16. Master plate of a very small Thai rented row-house kitchen, seen from the doorway at eye level. A narrow counter on the back wall with a two-burner tabletop gas stove (#7A7F86), its two round knobs facing the camera, both straight up (off); a small lidded steel pot; a plastic dish rack; a small window above. A grey-green household LPG cylinder (#6F8F86) on the floor beside the stove, joined by a thin, slightly worn rubber hose (#2E2E33), a small round valve wheel on top. A small standing fan on the floor by the doorway on the left. Cream-beige walls (#CFC4AE). MORNING. Knobs at about 45% from the top. No people. SAFE NO-TEXT
```

**`refs/alley_dry_master.png`** · 9:16 · ใน repo ไม่มีไฟล์ `scene01/refs/alley_master.png` จึงต้องทำใหม่จากคำบรรยายซอยของ scene01
```
STYLE. Vertical 9:16. ALLEY. Eye-level view down the middle of the soi at 8 p.m., BAITOEY's dark front door in the right third. No people. NO-TEXT
```
> ตรวจก่อนไปต่อ: ลูกบิดสองตัวตั้งตรงเหมือนกัน และซอยแห้งสนิท

---

## ขั้น 1–2 — รายช็อต

พาธภาพอ้างอิงนับจากโฟลเดอร์ `scene02/`

### ช่วง 1 — ฮุก

#### S01 · 0.0–5.3 · 🖼 (`push_in` เข้าหาช่องมืด)
Image 1 = `refs/alley_dry_master.png`
```
STYLE. Image 1: the soi and BAITOEY's front door. ALLEY. Waist-height close-up of her front door at night, just unlocked and open inwards a hand's span; pitch black inside. The street light lays a thin orange wedge on the doorstep; a very faint yellow-green haze (#D9E3A6) seeps out low through the gap. At the top-left edge her hand and mint sleeve still hold the key; no face. The dark gap is centred, 25–55% from the top. SAFE FRAME NO-TEXT
```

### ช่วง 2 — ปูเรื่อง (ตอนเช้า)

#### S02 · 5.3–8.8 · 🖼 (นิ่ง)
Image 1 = `../scene01/refs/baitoey_sheet.png`, Image 2 = `../scene01/refs/living_master.png`
```
STYLE. Image 1: BAITOEY. Image 2: room layout. LIVING. MORNING. Medium shot at a slight angle: BAITOEY stands by the front door, tote bag on her shoulder, leaving for work. Her hand has just come off the switch plate and hangs a few centimetres from it, not touching; hand and plate at about 50% from the top. She glances back toward the kitchen. Her head at about 38% from the left, 27% from the top. KEEP HANDS-OFF SAFE FRAME NO-TEXT
```
ป้าย "ใบเตย" อยู่ที่ (0.38, 0.20) ถ้าไม่ตรงหัวให้แก้ `overlays.at` · เปิด `caption_shade` เพราะภาพสว่าง

#### S03 · 8.8–12.2 · 🖼 (`push_in_slow`) · ช็อตเบาะแส และเป็นต้นแบบของ S13
Image 1 = `refs/kitchen_bt_master.png`, Image 2 = `../scene01/refs/baitoey_sheet.png`, Image 3 = `shots/S02.png`
```
STYLE. Image 1: the kitchen. Image 2: BAITOEY (hand and sleeve only). Image 3: style reference. MORNING. Low shot across the kitchen. Sharp foreground filling the left half: the standing fan, blades slowing to a stop with soft motion blur; her fingers at the top edge have just lifted off the knob on the fan's motor housing. Soft-focus background right: the stove and lidded pot; ONE of the two knobs is turned a few degrees off straight-up, not lined up with the other; the grey-green cylinder and its worn hose on the floor beside it. Nothing highlighted: the knob is an easy-to-miss detail at about 45% from the top. SAFE FRAME NO-TEXT
```
ห้ามมีวงกลมหรือลูกศรชี้ลูกบิด · เปิด `caption_shade`

#### S04 · 12.2–14.2 · 🖼 (`push_in_slow`)
Image 1 = `../scene01/refs/mom_sheet.png`
```
STYLE. Image 1: MOM. A small Thai home kitchen in the early morning, warm orange light (#E7A35A): wooden table with a rice cooker and a thermos, rattan baskets, red-and-cream checkered tablecloth, a wall clock with a blank face. Eye-level half-body shot of MOM beside the table, old phone at her ear, calm and caring. Head centred at about 27% from the top. KEEP SAFE FRAME NO-TEXT
```
ใช้ภาพ S04 ของ scene01 ซ้ำได้ถ้ามี · ป้าย "แม่" อยู่ที่ (0.5, 0.2) · เปิด `caption_shade`

#### S05 · 14.2–17.8 · 🖼 (`push_in_slow` เข้าหารูกุญแจ)
Image 1 = `../scene01/refs/baitoey_sheet.png`, Image 2 = `refs/alley_dry_master.png`, Image 3 = `shots/S02.png`
```
STYLE. Image 1: BAITOEY. Image 2: the soi (night there, morning here). Image 3: style reference. The same dry soi in soft morning sun. Medium shot from behind and slightly to the side: BAITOEY stands OUTSIDE her closed front door, back to camera, tote bag on her shoulder, yellow phone pinched between ear and shoulder, turning the key to lock it. All ground-floor windows shut. Head at about 40% from the left, 28% from the top; keyhole near the frame centre. KEEP SAFE FRAME NO-TEXT
```
ไม่ทำท่าเดินออกจากเฟรม ให้เสียงกุญแจ "กริ๊ก" ที่ 15.9 กับเสียงฝีเท้าเล่าแทน · เปิด `caption_shade`

### ช่วง 3 — ไต่ระดับ (สองทุ่ม)

#### S06 · 17.8–21.4 · 🖼 (`push_in_slow`) · จางผ่านดำ · ทำภาพนี้ก่อน
Image 1 = `../scene01/refs/baitoey_sheet.png`, Image 2 = `refs/alley_dry_master.png`
```
STYLE. Image 1: BAITOEY. Image 2: the soi. ALLEY. Wide eye-level shot from mid-soi at 8 p.m.; her house completely dark. BAITOEY, back to camera, pushes her front door wide open (pitch black inside) and raises her other hand to cover her nose. A very faint yellow-green haze spills over the doorstep. Head at about 55% from the left, 33% from the top. KEEP SAFE FRAME NO-TEXT
```

#### S07 · 21.4–25.1 · 🖼 (นิ่ง) · พื้นหลังการ์ด 2
Image 1 = `../scene01/refs/living_master.png`, Image 2 = `../scene01/refs/baitoey_sheet.png`, Image 3 = `shots/S06.png`
```
STYLE. Image 1: room layout. Image 2: BAITOEY. Image 3: night style reference. LIVING. NIGHT-LIGHT. From inside, looking back at the open front door: BAITOEY is a dark silhouette in the door frame, one step in, hand over her nose; orange light only rims her hair and shoulder. A long orange wedge of light crosses the dry floor toward the camera, the haze at ankle height inside it. At the right edge the white switch plate catches the light as a small rectangle, not emphasised. Head at about 50% from the left, 30% from the top. KEEP HANDS-OFF SAFE FRAME NO-TEXT
```

#### S08 · 25.1–28.7 · 🖼 (`pan_right` ตามมือ)
Image 1 = `../scene01/refs/baitoey_sheet.png`, Image 2 = `shots/S07.png`
```
STYLE. Image 1: BAITOEY. Image 2: the same dark room. NIGHT-LIGHT. Side close-up of the tote bag at her hip, no face. The bag's open mouth is left of centre at about 30–48% from the top; inside, a blank phone screen glows soft cool white, a thin edge of the yellow case showing. Her other hand, rimmed orange, has passed the bag WITHOUT taking the phone and reaches toward the wall on the right. HANDS-OFF SAFE FRAME NO-TEXT
```
ตัวเรนเดอร์ทำแสงจอกะพริบทุก 1 วินาทีเป็นจังหวะเครื่องสั่น ด้วย `wash` ในกรอบ [0.15, 0.24, 0.62, 0.50] ถ้าปากถุงในภาพจริงอยู่ที่อื่น ให้เลื่อน `box`

#### S09 · 28.7–32.3 · 🖼 (`pan_right`) · เดิมเป็น 🎬 แต่ Wan ทำให้มือแตะฝาสวิตช์ จึงใช้ภาพนิ่ง
Image 1 = `../scene01/refs/baitoey_sheet.png`, Image 2 = `shots/S07.png`
```
STYLE. Image 1: BAITOEY (hand and sleeve only). Image 2: the dark room. NIGHT-LIGHT. Side close-up flat along the cream wall: her hand slides right along the wall, orange light on the back of the hand. At the right edge, the plain white switch plate. Index finger extended, still a palm's width from the plate. Hand and plate at about 38–45% from the top. HANDS-OFF SAFE FRAME NO-TEXT
```
**Wan**
```
The hand slides slowly along the wall toward the switch plate, index finger extending, and stops a palm's width short. It never touches the plate. Static camera. KLING-STYLE
```
Negative เพิ่ม: `touching the switch, pressing, light turning on, glowing bulb, sparks, flash` · `clip_fit: "fit"`

### ช่วง 4 — หันเห

#### S10a · 32.3–34.4 · 🖼 (นิ่ง) · เดิมเป็น 🎬 แต่ Wan ให้ลุงยกบุหรี่ขึ้นสูบ จึงแยกเป็นภาพนิ่ง 2 ภาพ (S10a, S10b)
Image 1 = `../scene01/refs/uncle_som_sheet.png`, Image 2 = `refs/alley_dry_master.png`, Image 3 = `shots/S06.png`
```
STYLE. Image 1: UNCLE SOM. Image 2: the soi. Image 3: night style reference. ALLEY. SOM-02. Medium-wide full-body shot: UNCLE SOM, back from the corner shop with a small plain plastic bag, has stopped mid-step, nose lifted, sniffing, head turned toward BAITOEY's dark, wide-open door at the right edge. His lowered other hand holds a cigarette whose tip is a tiny dull orange dot: no flame, no smoke. Head at about 40% from the left, 30% from the top; feet near the bottom. KEEP SAFE FRAME NO-TEXT
```
**Wan**
```
The old man drops the cigarette and presses it out under his flip-flop; the orange dot goes dark. He stays in place, head turned to the door. Static camera. KLING-STYLE
```
Negative เพิ่ม: `flame, smoke cloud, sparks, walking away, torch beam, light beam` · ป้าย "ลุงสม" อยู่ที่ (0.40, 0.23) · ปรับ `clip_start` ให้จังหวะเหยียบตรง 34.2 ถ้าใช้ภาพนิ่ง เสียงรองเท้าใน 34.2–35.2 เล่าแทนได้

#### S10b · 34.4–35.2 · 🖼 (นิ่ง) · ภาพแทรกเท้าเหยียบบุหรี่ ตัดตรงเสียงรองเท้าแตะ
Image 1 = `../scene01/refs/uncle_som_sheet.png`, Image 2 = `shots/S10a.png`
```
STYLE. Image 1: UNCLE SOM (feet and flip-flops only). Image 2: the same soi at night. ALLEY. Low close-up at ground level on the dry asphalt in orange street light: his worn flip-flop pressing down on a cigarette butt. The tip is already dark: no glow, no smoke, no flame. The bottom of the small plastic bag hangs at the top edge. Flip-flop at about 50% from the top. SAFE FRAME NO-TEXT
```
Negative เพิ่ม: `flame, smoke, glowing tip, sparks, lighter` · ภาพนี้ต้องบอกชัดว่าบุหรี่ดับแล้ว เพราะเรื่องนี้คือแก๊สรั่ว

#### S11 · 35.2–38.4 · 🖼 (`shake`)
Image 1 = `../scene01/refs/uncle_som_sheet.png`, Image 2 = `shots/S10a.png`
```
STYLE. Image 1: UNCLE SOM. Image 2: the same soi. SOM-02. Slightly low-angle half-body shot: UNCLE SOM stands OUTSIDE right beside BAITOEY's door frame, one palm raised firmly in a stop gesture, shouting into the dark doorway (eyes wide, no mouth). Other hand empty at his side. Behind him the soi and the orange street lamp; the dark doorway fills the right edge. Head at about 40% from the left, 28% from the top. KEEP SAFE FRAME NO-TEXT
```
บทให้ลุงถือไฟฉายดับชี้พื้น แต่ภาพนี้ทำตามผลตรวจข้อ 11 (ห้อยที่เอว) เพื่อกันโมเดลวาดลำแสง

### ช่วง 5 — หักมุม

#### S12a · 38.4–39.2 · 🖼 (นิ่ง) + S12b · 39.2–42.6 · 🖼 (`push_in_slow`) ใช้ภาพเดียวกัน
Image 1 = `../scene01/refs/baitoey_sheet.png`, Image 2 = `shots/S09.png`
```
STYLE. Image 1: BAITOEY (finger and skin tone only). Image 2: the same wall. NIGHT-LIGHT. Extreme side close-up along the wall: her index fingertip hangs about ONE CENTIMETRE from the plain white switch plate, a clear thin gap of dark air between them; NOT touching. Orange light rims finger and plate; black background. Both at about 40% from the top. HANDS-OFF SAFE FRAME NO-TEXT
```
บันทึกเป็น `shots/S12a.png` S12b ใช้ภาพนี้ผ่าน `image_from` ตัวเรนเดอร์ใส่แฟลชขาวต้นช็อตและขอบแดงเลือดหมู (`edge`) ห้ามมีประกายไฟในภาพ

#### S13 · 42.6–46.2 · 🖼 (`push_in` เข้าหาลูกบิด)
**แก้ภาพ S03 ในแชตเดิม** · Image 1 = `shots/S03.png`, Image 2 = `shots/S07.png`
```
Edit Image 1 into the same moment at night, same framing. NIGHT-LIGHT, matching the night style of Image 2: dark navy kitchen, faint orange light leaking in from the living room. Switch focus: the foreground fan becomes a soft dark blur with still blades and no hand; the stove is now sharp, the off-angle knob catching orange light on its edge so it clearly doesn't line up with the other. Haze thickest around the base of the cylinder. Keep everything else the same. SAFE FRAME NO-TEXT
```

#### S14 · 46.2–50.1 · 🎬 (ภาพนิ่งสำรอง: `pull_out`) · พื้นหลังการ์ด 1
Image 1 = `../scene01/refs/baitoey_sheet.png`, Image 2 = `shots/S12a.png`
```
STYLE. Image 1: BAITOEY (hand and sleeve only). Image 2: the same wall. NIGHT-LIGHT. Side close-up of the wall by the door: the white switch plate in the upper middle at about 35% from the top, catching orange light. Her hand is already pulling back from it, fingers starting to curl; not touching. No face. HANDS-OFF SAFE FRAME NO-TEXT
```
**Wan**
```
The hand slowly draws back from the switch plate, curls into a loose fist and leaves the frame. The untouched plate stays alone in the orange light. Static camera. KLING-STYLE
```
Negative เพิ่ม: `touching the switch, pressing, light turning on, sparks, flash` · `freeze_at: 49.7` ค้างฝาสวิตช์ 0.4 วินาทีหลังกล่องแดง #27 มือจึงต้องออกจากเฟรมภายใน 3.5 วินาทีแรก

### ช่วง 6 — บทเรียน

#### S15 · 50.1–53.7 · 🃏 การ์ด 1
ข้อความตาม 01b ใบ 1 (อยู่ใน scene.json แล้ว) พื้นหลังเป็นภาพ S14 เบลอ ตัวเรนเดอร์ยังวาดไอคอนบนการ์ดไม่ได้ จึงไม่มีไอคอนตามบท

#### S16 · 53.7–55.7 · 🎬 (ภาพนิ่งสำรอง: นิ่ง)
Image 1 = `refs/kitchen_bt_master.png`, Image 2 = `../scene01/refs/baitoey_sheet.png`, Image 3 = `shots/S13.png`
```
STYLE. Image 1: the kitchen. Image 2: BAITOEY (hand and sleeve only). Image 3: the kitchen at night. NIGHT-LIGHT. High-angle close-up looking down at the top of the gas cylinder: her hand grips the small round valve wheel, turning it closed; the hose leads away out of focus. Blurred on the counter behind, both stove knobs now straight and lined up. Hand and valve at about 35–45% from the top. No face. HANDS-OFF SAFE FRAME NO-TEXT
```
**Wan**
```
The hand turns the valve wheel clockwise until it stops. Nothing else moves. Static camera. KLING-STYLE
```
Negative เพิ่ม: `flame, fire, sparks, gas cloud, cylinder moving, extra hands` · `clip_fit: "fit"`

#### S17 · 55.7–59.3 · 🎬 (ภาพนิ่งสำรอง: `tilt_down_push` เอียงลงหาพัดลม)
Image 1 = `../scene01/refs/living_master.png`, Image 2 = `../scene01/refs/baitoey_sheet.png`, Image 3 = `shots/S07.png`, Image 4 = `shots/S03.png`
```
STYLE. Image 1: room layout. Image 2: BAITOEY. Image 3: night style reference. Image 4: the standing fan. LIVING. NIGHT-LIGHT. Wide shot from the back corner near the kitchen doorway: BAITOEY, back to camera, pushes the front-wall window wide open. The front door is already wide open; orange light now enters as two beams, door and window, and the low haze starts drifting toward the door. Outside, UNCLE SOM is a small dark silhouette in the soi, not coming in, no torch light. Lower-left foreground: the fan from Image 4, switched off, blades still, untouched. Her head at about 45% from the left, 30% from the top. KEEP HANDS-OFF SAFE FRAME NO-TEXT
```
**Wan**
```
The woman pushes the window open wide; the faint floor haze starts drifting slowly toward the open door. The fan in the foreground stays completely still. Static camera. KLING-STYLE
```
Negative เพิ่ม: `fan blades spinning, lamp turning on, glowing bulb, walking, turning around` · `clip_fit: "fit"`

#### S18 · 59.3–62.8 · 🃏 การ์ด 2
ข้อความตาม 01b ใบ 2 พื้นหลังเป็นภาพ S07 เบลอ

#### S19 · 62.8–66.1 · 🎬 (ภาพนิ่งสำรอง: `pull_out`)
Image 1 = `../scene01/refs/baitoey_sheet.png`, Image 2 = `../scene01/refs/uncle_som_sheet.png`, Image 3 = `shots/S06.png`
```
STYLE. Image 1: BAITOEY. Image 2: UNCLE SOM. Image 3: the same soi. ALLEY. SOM-02. Wide shot from mid-soi: BAITOEY and UNCLE SOM stand side by side in the soi, a few steps from her house, under the street lamp. Behind them the dark house with its door and window wide open. Her hand is in her tote bag, about to take out the phone. Heads at about 30% from the top (her at 40% from the left, him at 62%). KEEP SAFE FRAME NO-TEXT
```
**Wan**
```
The woman takes the yellow phone out of her tote bag and lifts it to her ear. The old man stays still. Static camera. KLING-STYLE
```
Negative เพิ่ม: `text on screen, walking, torch beam, light beam` · ตัดท่าเดินข้ามธรณีประตูออก ภาพเริ่มตอนยืนในซอยแล้ว ปรับ `clip_start` ให้โทรศัพท์ถึงหูราว 64.4 ตรงกับซับ #36

#### S20a · 66.1–69.2 · 🃏 การ์ด 3
ข้อความตาม 01b ใบ 3 ป้าย "เบอร์ที่ควรรู้" แถว 199 ขึ้นแถบเน้นที่ 1.6 วินาที (`hl_at`) ตรงกับซับ #38 พื้นหลังเป็นภาพ S20b เบลอ

### ช่วง 7 — ปิดท้าย

#### S20b · 69.2–71.0 · 🖼 (นิ่ง ตัวเรนเดอร์จางดำให้)
Image 1 = `../scene01/refs/baitoey_sheet.png`, Image 2 = `../scene01/refs/uncle_som_sheet.png`, Image 3 = `shots/S19.png`
```
STYLE. Image 1: BAITOEY. Image 2: UNCLE SOM. Image 3: the same soi. ALLEY. SOM-02. Medium-wide from behind and to one side: BAITOEY, yellow phone at her ear (screen hidden), and UNCLE SOM stand under the street lamp, backs half-turned to camera, looking at her dark house with door and window wide open. Quiet, the danger over. Heads at about 28–32% from the top. KEEP SAFE FRAME NO-TEXT
```

---

## สรุปไฟล์ที่ต้องได้

| โฟลเดอร์ | ไฟล์ |
|---|---|
| `refs/` | kitchen_bt_master, alley_dry_master |
| `shots/` | S01, S02, S03, S04, S05, S06, S07, S08, S09, S10a, S10b, S11, S12a, S13, S14, S16, S17, S19, S20b รวม 19 ภาพ |
| `clips/` (Wan) | S14, S16, S17, S19 รวม 4 คลิป (S09 และ S10 ใช้ภาพนิ่ง เพราะ Wan ทำให้มือแตะสวิตช์ และให้ลุงสูบบุหรี่) |
| `vo/` | 01–39 (`.wav`) |
| `audio/` | `music.wav` และ `ambience.wav` ยาว 71.0 วินาที |

วางไฟล์แล้วรัน `python3 tools/render_scene.py scene02/scene.json` จากโฟลเดอร์ `ai-drama/` ช็อตที่ยังไม่มีไฟล์จะขึ้นภาพแทนชั่วคราว ห้ามใช้ `--temp-audio` เพราะเสียงชั่วคราวเป็นเสียงฝน

## เสียง

### เสียงพากย์: หนึ่งไฟล์ต่อหนึ่งแถวซับ

- บทเรียนจาก scene01 r1: ไฟล์ที่คลุมหลายแถวทำให้เสียงล้นช่อง รอบนี้จึงทำ `vo/01.wav` ถึง `vo/39.wav` ตามเลขซับ ตัวเรนเดอร์วางแต่ละไฟล์ที่เวลาเริ่มของแถว
- บทพูดใช้ส่วน D ของ `02_fable_script.md` ยกเว้น **#29 ซึ่งเปลี่ยนเป็น "สวิตช์ อาจเกิดประกายไฟ"** (ต่อจาก #28 แล้วลงเสียงจบ)
- ความยาวไฟล์รวมหางเสียงต้องไม่เกินช่องของแถว #19 ต้องจบก่อน 34.2 และ #21 ก่อน 38.4
- ท่อนที่ลงท้ายด้วย "→" (#1, 17, 22, 26, 28, 33, 35, 37) ให้ค้างเสียงไว้ #38 อ่านว่า "โทร หนึ่ง เก้า เก้า"

| ผู้พูด | แถว | เสียง |
|---|---|---|
| ผู้บรรยาย | 1–4, 6–7, 10–12, 14–15, 17–19, 22–29, 32–39 | ชาย ทุ้ม นิ่ง ช้า ไม่เล่นใหญ่ #27 หนักที่สุดของเรื่อง |
| ใบเตย | 5, 9, 13, 16 | หญิง 24 ปี เสียงใส เหนื่อยๆ ดื้อเงียบ #13 และ #16 อู้อี้เพราะปิดจมูก |
| แม่ | 8 | หญิง 52 ปี อุ่น พูดตรง เสียงผ่านโทรศัพท์ (ตัดย่านเหลือราว 300–3400 Hz) |
| ลุงสม | 20, 21, 30, 31 | ชาย 60 ปี ดังฟังชัด #20–21 ตะโกนสุดเสียง #21 ตัดทันทีที่ 38.4 ส่วน #30–31 ดังแต่นิ่ง |

ใช้ผู้พากย์ชุดเดิมจาก scene01 บทพูดตัวละครต้องไม่เกิน 4 พยางค์ต่อวินาที

### เสียงประกอบ (`audio/ambience.wav`) และดนตรี (`audio/music.wav`)

ทั้งสองไฟล์ยาวเต็มไทม์ไลน์ ตัวเรนเดอร์หรี่เสียงตามจังหวะเองไม่ได้ ช่องเงียบจึงต้องตัดไว้ในไฟล์

**เสียงฟู่ (ผลตรวจข้อ 9):** ให้ได้ยินเบาๆ **เฉพาะ S13–S15 (42.6–53.7)** แล้วหยุดใน S16 ตอนวาล์ว "กึก" ช่วง S01–S12 ห้ามมีเสียงฟู่ ให้ใช้เสียงซอย ห้องเงียบ และดนตรีลากต่ำแทน สิ่งที่บอกว่าแก๊สรั่วคือกลิ่น

| เวลา | เสียง |
|---|---|
| 0.0–5.3 | ซอยกลางคืน แมลง มอเตอร์ไซค์ไกลๆ กุญแจคลิก ดนตรีกระแทกเบาที่ 1.9 |
| 5.3–14.2 | นกตอนเช้า สวิตช์ "แก๊ก" ที่ 5.3 พัดลมหมุนช้าลงจนเงียบใน S03 ครัวแม่มีนาฬิกาแขวนเดิน |
| 14.2–17.8 | กุญแจล็อก "กริ๊ก" ที่ 15.9 ฝีเท้าเดินห่าง ดนตรีลากต่ำเริ่มเข้า |
| 17.8–25.1 | แมลงกลางคืน บานประตูเปิด แล้วเป็นเสียงห้องเงียบ ซอยอู้อี้อยู่ข้างนอก |
| 25.1–31.5 | โทรศัพท์สั่น "ครืด… ครืด…" ในถุงผ้า |
| 28.7–34.2 | ดนตรีไต่ระดับแล้วค้างโน้ตเดียว เสียงถุงพลาสติกของลุงสม |
| **34.2–35.2** | **เงียบทุกแทร็ก** เหลือแค่เสียงรองเท้าแตะขยี้บุหรี่ "ครืด" |
| 35.2–38.4 | ดนตรีกระแทกที่ 35.2 เสียงตะโกนก้องเข้าบ้าน |
| **38.4–39.2** | **เงียบสนิททุกแทร็ก** ทั้งดนตรี บรรยากาศ และเสียงหายใจ (ตัวเรนเดอร์ปิดเสียงให้เองด้วย `audio.silence` ควรทำดนตรีให้จางก่อนถึงช่วงนี้) |
| 39.2 | เสียง "ฟึ่บ" สั้นๆ พร้อมแฟลช แล้วเหลือเสียงห้องเงียบ |
| 42.6–50.1 | เสียงฟู่เริ่มและดังที่สุดใน S13 ดนตรีลากต่ำกลับมาในโน้ตที่ต่ำลง กระแทกต่ำที่ 47.9 แล้วค้างไว้ |
| 50.1–53.7 | ติ๊กตอนการ์ดขึ้น เสียงฟู่เบาลงอยู่ใต้ดนตรี |
| 53.7–55.7 | วาล์ว "กึก" ราว 55.0 ตรงกับคลิป แล้วเสียงฟู่หยุด |
| 55.7–59.3 | บานหน้าต่างเปิด ลมเบาๆ เสียงซอยชัดขึ้น ดนตรีคลายลง |
| 59.3–66.1 | ติ๊กตอนการ์ดขึ้น ใบเตยหายใจออกยาวที่ 62.8 (ไม่มีซับ ใส่ในไฟล์นี้) กดโทรศัพท์ที่ 64.4 |
| 66.1–69.2 | ติ๊กตอนการ์ดขึ้น สัญญาณรอสายเบาๆ สองครั้ง |
| 69.2–71.0 | แมลงกลางคืน ดนตรีจบด้วยโน้ตเดียวแล้วจางหมดพร้อมภาพ |
