# 04 — พรอมต์รายช็อต scene01 สำหรับ Nano Banana และ Kling 3.0 (Opus)

- **Nano Banana:** สร้างภาพนิ่งทุกช็อต รวมภาพอ้างอิงตัวละครและฉาก
- **Kling 3.0:** แปลงภาพนิ่งเป็นคลิป เฉพาะช็อตที่มีป้าย 🎬
- **ตัวเรนเดอร์ของเรา:** วาดป้ายชื่อตัวละคร การ์ดข้อมูล ซับ และเอฟเฟกต์ภาพ แล้วตัดต่อรวมเป็นวิดีโอ

ป้ายประเภทช็อต:
- 🖼 = ภาพนิ่งจาก Nano Banana ตัวเรนเดอร์เคลื่อนกล้องให้เอง
- 🎬 = ภาพจาก Nano Banana แล้วนำไปทำคลิปใน Kling
- 🃏 = การ์ดที่ตัวเรนเดอร์วาดเอง ไม่ต้องสร้างภาพ

---

## การตั้งค่า

### Nano Banana

| ตั้งค่า | ค่า | เหตุผล |
|---|---|---|
| โมเดล | **Nano Banana Pro** สำหรับภาพอ้างอิงและภาพจริง / **Nano Banana 2** สำหรับร่างเร็วๆ | รุ่น Pro คุมตัวละครให้เหมือนเดิมจากภาพอ้างอิงได้ดีกว่า |
| สัดส่วนภาพ | **9:16** (ภาพอ้างอิงตัวละครใช้ 16:9) | ต้องเลือกในเครื่องมือ และเขียนในพรอมต์ด้วย |
| ความละเอียด | 2K | ตัวเรนเดอร์ย่อเป็น 1080×1920 ให้เอง และใช้ส่วนที่เกินเป็นที่เผื่อตอนเคลื่อนกล้อง |
| ภาพอ้างอิง | แนบตามที่ระบุในแต่ละช็อต แล้ว **บอกในพรอมต์ว่าภาพไหนทำหน้าที่อะไร** ("Image 1 is…") | ถ้าไม่บอก โมเดลจะเดาบทบาทของภาพเอง |
| Negative prompt | Nano Banana ไม่มีช่องนี้ ให้ปิดท้ายพรอมต์ด้วยบล็อก `NO-TEXT` เสมอ | ป้องกันไม่ให้โมเดลเขียนตัวอักษรลงในภาพ |

วิธีทำงานที่ช่วยให้ภาพเหมือนกันทุกช็อต:
1. **แชตละสถานที่** แยกแชตเป็นห้องนั่งเล่น ซอย และครัว แล้วแนบภาพอ้างอิงตั้งแต่ข้อความแรก
2. **ใช้ภาพที่ผ่านแล้วเป็นภาพอ้างอิงลีลา** ภาพแรกที่ได้ดี (แนะนำ S01) ให้แนบเป็น "style anchor" ในช็อตต่อๆ ไป
3. **แก้ภาพแทนการสั่งใหม่** ถ้าภาพผิดนิดเดียว ให้พิมพ์ "Edit this image: … Keep everything else exactly the same." ในแชตเดิม

### Kling 3.0 (Image to Video)

| ตั้งค่า | ค่า |
|---|---|
| โหมด | Image to Video, **Pro / 1080p** |
| เฟรมเริ่ม | ภาพของช็อตนั้น (`shots/<ID>.png`) |
| เฟรมจบ | ใช้เฉพาะ S13, S15 และ S18c ภาพเฟรมจบทำจาก Nano Banana ตามที่ระบุ |
| ความยาว | **3 วินาที** (ถ้าแพลตฟอร์มให้ขั้นต่ำ 5 วินาที ก็ใช้ 5 วินาทีได้ ตัวเรนเดอร์ตัดหรือเร่งให้พอดีช็อตเอง) |
| เสียงในตัว (Native audio) | **ปิด** เราทำเสียงพากย์และเสียงประกอบแยกเอง และปิดแล้วถูกกว่า |
| Elements (ภาพอ้างอิงตัวละคร) | ถ้าแพลตฟอร์มมี ให้ใส่ `refs/baitoey_sheet.png` ในช็อตที่มีใบเตย บางแพลตฟอร์มใช้ร่วมกับเฟรมจบไม่ได้ ถ้าใช้ไม่ได้ให้ข้ามไป |
| การยึดตามพรอมต์ (cfg/relevance) | ถ้ามีแถบนี้ ให้ปรับไปทาง "ยึดพรอมต์" ราว 0.6–0.7 ภาพจะได้ไม่กลายเป็นสามมิติ |

**KLING-STYLE** (ต่อท้ายทุกพรอมต์ Kling)
```
Flat 2D vector animation with limited, subtle motion. The art style, colours, lighting and character design stay exactly the same as the start frame. No cuts.
```

**KLING-NEG** (ใส่ช่อง Negative prompt ทุกช็อต)
```
3D render, realistic, photorealistic, anime, morphing, melting, warping, distorted body, extra limbs, extra fingers, face changing, mouth, lips, talking, text, letters, subtitles, watermark, logo, new characters appearing, scene cut, fast camera movement, strobe flicker, oversaturated colours
```

เมื่อได้คลิปแล้ว บันทึกเป็น `scene01/clips/<ID>.mp4` วิธีที่ตัวเรนเดอร์ใช้คลิปตั้งไว้ใน `scene.json` แล้ว:
- ค่าปกติคือใช้ช่วงต้นคลิปตามความยาวช็อต
- `clip_fit: "fit"` คือบีบทั้งคลิปให้พอดีช็อต
- `clip_start` คือเลื่อนจุดเริ่มเข้าไปในคลิป ใช้เมื่อช่วงต้นคลิปไม่สวย

---

## บล็อกที่ใช้ซ้ำใน Nano Banana

**STYLE** (วางต้นพรอมต์ทุกภาพ)
```
A flat 2D vector illustration in a minimalist motion-graphics style: simple geometric characters with tiny dot eyes and no mouth, slender limbs, soft gradient shading, a muted desaturated palette, subtle film grain and a heavy dark vignette. Cinematic composition with soft depth of field.
```

**FRAME** (ภาพช็อตทุกภาพ)
```
Vertical 9:16 frame. Keep the horizontal band at about 58–68% of the frame height free of faces and important details (subtitles go there).
```

**KEEP** (ช็อตที่มีตัวละคร)
```
Keep the character's face, hairstyle, outfit colours and body proportions exactly as in the character sheet.
```

**NO-TEXT** (ปิดท้ายทุกภาพ)
```
Do not include any text, letters, numbers, captions, signs with writing, logos or watermarks anywhere in the image.
```

### ตัวละคร (จากบรีฟ Sonnet ใช้ในภาพอ้างอิงขั้น 0)

- **BAITOEY:** a young Thai woman about 24, slim narrow build, shoulder-length straight black hair (#1A1A22) with a short blunt fringe, two small dot eyes and no mouth, an oversized pale mint-green t-shirt (#A9D6C4), dark grey knee-length shorts (#3A3F4B), bare feet, a smartphone with a yellow case (#F2C14E)
- **MOM:** a Thai mother about 52, short permed dark brown hair (#3B2A22) with a few grey strands, a round face with two small dot eyes and no mouth, a faded dusty-rose floral blouse with cream flowers (#C98A8A, #F3E6C9), a plain dark sarong skirt (#4A3A34), a small gold necklace, an old smartphone, medium soft build
- **UNCLE SOM:** a Thai neighbour about 60, balding with short grey-white hair on the sides (#C9C9C9), two small dot eyes and no mouth, a faded navy sleeveless undershirt (#2F3C5E), a checkered teal-and-grey cloth sarong (#4F7F86), a small torch flashlight with a warm beam, stocky build

---

## ขั้น 0 — ภาพอ้างอิง (Nano Banana Pro) บันทึกไว้ใน `scene01/refs/`

**`refs/baitoey_sheet.png`** · 16:9
```
STYLE. Create a character reference sheet for an animated short film. The character is BAITOEY: <วางคำอธิบาย BAITOEY>. Show her five times on a plain warm cream background (#F3E6C9), evenly spaced from left to right: front view standing, three-quarter view, side view, back view, and sitting on a step hugging her knees. Same scale and proportions in every pose, full body, even soft lighting. Landscape 16:9. NO-TEXT
```

**`refs/mom_sheet.png`** · 16:9
```
STYLE. Create a character reference sheet for an animated short film. The character is MOM: <วางคำอธิบาย MOM>. Show her four times on a plain warm cream background (#F3E6C9): front view, three-quarter view, side view, and standing with the phone held to her ear. Same scale in every pose, full body. Landscape 16:9. NO-TEXT
```

**`refs/uncle_som_sheet.png`** · 16:9
```
STYLE. Create a character reference sheet for an animated short film. The character is UNCLE SOM: <วางคำอธิบาย UNCLE SOM>. Show him four times on a plain warm cream background (#F3E6C9): front view, three-quarter view, side view, and leaning forward with one hand raised in a stop gesture while pointing his torch. Same scale in every pose, full body. Landscape 16:9. NO-TEXT
```

**`refs/living_master.png`** · 9:16
```
STYLE. Vertical 9:16. A wide establishing view of a narrow Thai row-house living room at night, seen from the top of a wooden staircase on the right. Cream-beige walls (#CFC4AE) in the dim, a small old refrigerator and a stack of cardboard boxes against the left wall, an orange extension power strip (#E58A3C) lying on the dry floor beside the fridge with the fridge plug in it, the front door on the far wall, a grey breaker box high on the far wall, one weak warm ceiling bulb (#E7A35A), deep navy shadows (#1B2440). No people. NO-TEXT
```

**`refs/alley_master.png`** · 9:16
```
STYLE. Vertical 9:16. A flooded narrow Thai soi at 1 a.m., eye-level view down the middle. Rows of two-storey shophouses on both sides, dark teal-brown floodwater (#2D4147) covering the road, perfectly still like a mirror, light rain streaks, deep navy sky (#1B2440), pale grey mist. All houses are dark. No people. NO-TEXT
```

> ตรวจภาพอ้างอิงก่อนไปขั้นต่อไป: ตัวละครต้องไม่มีปาก ตาเป็นจุดเล็ก และสีชุดตรงกับ HEX ที่กำหนด ถ้ายังไม่ได้ ให้แก้ด้วยคำสั่ง "Edit this image" จนกว่าจะผ่าน

---

## ขั้น 1–2 — รายช็อต

ใน Nano Banana ให้แทนคำว่า STYLE, FRAME, KEEP และ NO-TEXT ด้วยบล็อกเต็มด้านบน

### ช่วง 1 — ฮุก

#### S01 · 0.0–3.2 · 🖼 (กล้องดันเข้าช้าๆ)
**Nano Banana** · Image 1 = `alley_master`
```
STYLE. Using Image 1 as the set reference, show the same flooded soi at 1 a.m. from the middle of the street at eye level. Every house is completely dark except ONE house on the left whose ground-floor window glows warm orange (#E7A35A), casting a long reflection on the still water. Light rain, no people, a lonely quiet mood. The lit window sits in the upper-left third of the frame. FRAME NO-TEXT
```
หมายเหตุ: ภาพนี้เป็นทั้ง style anchor ของช็อตอื่นๆ และเป็นภาพตั้งต้นของ S14

#### S02 · 3.2–7.2 · 🎬
**Nano Banana** · Image 1 = `living_master`
```
STYLE. Same house as Image 1. An extreme low, floor-level close-up of the gap under the front door. Murky green-teal floodwater is seeping in under the door and spreading across the dry floor tiles toward the camera. Out of focus at the right edge: the tip of the orange power strip lying on the floor. The ceiling bulb reflects on the thin water. FRAME NO-TEXT
```
**Kling** · 5 วินาที (ตัวเรนเดอร์ใช้ 4.0 วินาทีแรก)
```
Murky floodwater slowly seeps in under the door and spreads across the tiles toward the camera. Gentle ripples; the ceiling-bulb reflection wobbles. Static camera. KLING-STYLE
```

### ช่วง 2 — ปูเรื่อง

#### S03 · 7.2–9.4 · 🖼
**Nano Banana** · Image 1 = `baitoey_sheet`, Image 2 = `living_master`, Image 3 = S01 (style anchor)
```
STYLE. Image 1 is the character BAITOEY, Image 2 is the room, Image 3 is the art-style reference. A medium-wide shot from a corner of the room: BAITOEY stands halfway up the wooden staircase carrying a cardboard box, her yellow phone pinched between ear and shoulder. Her head is at about 60% from the left and 27% from the top of the frame. Below her: the old fridge, the stacked boxes and the orange power strip on the floor beside the fridge. A thin sheet of water covers part of the floor but has not reached the power strip yet. Dim orange ceiling light. KEEP FRAME NO-TEXT
```
ป้ายชื่อ "ใบเตย" ตัวเรนเดอร์วางไว้ที่ (0.62, 0.20) ถ้าไม่ตรงหัว ให้ปรับ `overlays.at` ใน scene.json

#### S04 · 9.4–13.1 · 🖼 (กล้องดันเข้าช้าๆ)
**Nano Banana** · Image 1 = `mom_sheet`, Image 2 = S01 (style anchor)
```
STYLE. Image 1 is the character MOM, Image 2 is the art-style reference. A small Thai home kitchen at night in warm orange light (#E7A35A): a wooden table with a rice cooker and a thermos, rattan baskets on shelves, a red-and-cream checkered tablecloth (#8E2B2B, #F3E6C9), a wall clock. MOM stands beside the table in an eye-level medium shot, phone at her ear, her other hand resting on the table, worried but calm. Her head is centred horizontally at about 27% from the top. Warm and cosy, in contrast to the cold blue night scenes. KEEP FRAME NO-TEXT
```

#### S05 · 13.1–16.5 · 🖼 (ช็อตเบาะแส ห้ามทำให้ปลั๊กเด่นเกินไป)
**Nano Banana** · Image 1 = `living_master`, Image 2 = `baitoey_sheet`
```
STYLE. Same room as Image 1. A low floor-level close-up of the fridge base and the orange power strip lying on the floor, the fridge plug inserted and a tiny red power-switch light glowing. The edge of a thin sheet of water creeps toward the power strip, about a palm's width away. In the softly blurred background: BAITOEY's bare feet (from Image 2) resting on a dry stair step well above the floor. Calm, ordinary-looking, nothing dramatic. FRAME NO-TEXT
```

#### S06 · 16.5–19.7 · 🖼
**Nano Banana** · Image 1 = `baitoey_sheet`, Image 2 = `alley_master`, Image 3 = S01
```
STYLE. Image 1 is BAITOEY, Image 2 is the soi outside, Image 3 is the art-style reference. An over-the-shoulder shot from behind BAITOEY standing on the stairs, looking out through a window at the soi: every neighbouring house is pitch dark, only rooftop silhouettes and rain streaks. On the window glass floats a warm orange reflection of her own ceiling bulb. Warm rim light on her hair and shoulder. A false sense of comfort. KEEP FRAME NO-TEXT
```

### ช่วง 3 — ไต่ระดับ

#### S07a · 19.7–21.9 · 🎬
**Nano Banana** · Image 1 = `living_master`, Image 2 = `baitoey_sheet`
```
STYLE. Same room as Image 1, now flooded. A high-angle shot from the top of the staircase looking down at the whole ground floor, covered with murky green-teal water. A flip-flop and a plastic basin float. The power strip is submerged, only a faint orange shape beside the fridge. BAITOEY (Image 2) stands on the third step from the bottom with dry feet, small in the lower-right of the frame. KEEP FRAME NO-TEXT
```
**Kling** · 3 วินาที
```
A long dark shape glides just under the water surface past the bottom of the stairs, leaving a soft wake. The ceiling bulb flickers once. The woman on the stairs flinches. Slow, calm camera. KLING-STYLE
```
Negative เพิ่ม: `snake head, monster, creature emerging, big splash`

#### S07b · 21.9–25.1 · 🖼 (กล้องดันเข้า)
**Nano Banana** · Image 1 = `baitoey_sheet`, Image 2 = S07a
```
STYLE. Image 1 is BAITOEY, Image 2 is the same scene a moment earlier. A medium half-body shot of BAITOEY on the stairs, her head snapping toward a dark back door off-frame left, flickering bulb light across her face, tense. Dark water fills the bottom of the frame. Her face is in the upper half of the frame. KEEP FRAME NO-TEXT
```

#### S08 · 25.1–28.7 · 🃏 การ์ด 1 (15 ซม.)
ตัวเรนเดอร์ใช้ภาพ S07a เบลอเป็นพื้นหลังให้เอง

#### S09 · 28.7–32.6 · 🖼 (กล้องดันเข้าช้าๆ)
**Nano Banana** · Image 1 = `alley_master`, Image 2 = `uncle_som_sheet`, Image 3 = S01
```
STYLE. Image 1 is the soi, Image 2 is UNCLE SOM, Image 3 is the art-style reference. A POV from inside the house through the open front door; the dark door frame is a foreground silhouette. Outside, the soi water is perfectly still like a mirror, a plastic bag floating motionless. Across the soi, UNCLE SOM's house is dark except for a warm torch beam moving in an upstairs window, his silhouette faintly visible. That window is centred horizontally at about 36% from the top. FRAME NO-TEXT
```

#### S10 · 32.6–35.2 · 🎬
**Nano Banana** · Image 1 = `baitoey_sheet`, Image 2 = `living_master`
```
STYLE. A side, low close-up of the last dry wooden stair step and the dark water surface just below it, in the room from Image 2. BAITOEY's bare foot and lower leg (skin tone and grey shorts as in Image 1) are just lifting off the step. The ceiling-bulb reflection shimmers on the water. The foot does NOT touch the water. FRAME NO-TEXT
```
**Kling** · 3 วินาที
```
The bare foot slowly lifts off the dry step and lowers toward the water, stopping just above the surface without touching it. The bulb reflection trembles. Static camera. KLING-STYLE
```
Negative เพิ่ม: `foot touching water, splash, wading, stepping into water`

### ช่วง 4 — หันเห

#### S11 · 35.2–38.4 · 🎬
**Nano Banana** · Image 1 = `uncle_som_sheet`, Image 2 = `alley_master`
```
STYLE. Image 1 is UNCLE SOM, Image 2 is the soi. A medium shot of UNCLE SOM leaning out of his upstairs window across the soi, one hand raised in a stop gesture, the other pointing his torch straight at the camera; the warm beam cuts through the rain and flares softly. His house has no electric light at all, only the torch. KEEP FRAME NO-TEXT
```
**Kling** · 3 วินาที
```
The old man waves his raised hand urgently in a stop gesture while his torch beam swings toward the camera, creating a soft warm flare through the falling rain. Slight handheld shake. KLING-STYLE
```
Negative เพิ่ม: `mouth opening, lip sync`

#### S12 · 38.4–42.4 · 🎬 (ภาพค้างที่ 41.6 ตัวเรนเดอร์ทำให้เอง)
**Nano Banana** · Image 1 = `living_master`
```
STYLE. An underwater close-up in the flooded room from Image 1: the orange power strip lies submerged beside the fridge base, its red switch light still on. One tiny blue-white spark at a single socket, a few small bubbles rising, the ceiling light shimmering through the water surface above. A dark maroon (#8E2B2B) vignette at the edges. No people. FRAME NO-TEXT
```
**Kling** · 5 วินาที (ตัวเรนเดอร์ใช้ 3.0 วินาทีแรก แล้วค้างภาพ)
```
Underwater: one small blue-white spark flickers once at a socket of the power strip, tiny bubbles rise, light shimmers through the water surface. Slow push-in. KLING-STYLE
```
Negative เพิ่ม: `explosion, fire, big lightning bolt, person`

### ช่วง 5 — หักมุม

#### S13 · 42.4–45.8 · 🎬 ใช้เฟรมเริ่มและเฟรมจบ (แฟลชขาวตอนต้นช็อต ตัวเรนเดอร์ทำให้เอง)
**Nano Banana (เฟรมเริ่ม → `shots/S13.png`)** · Image 1 = `baitoey_sheet`, Image 2 = S10
```
STYLE. Same place and art style as Image 2. An extreme close-up at water level, from the side: BAITOEY's toes (Image 1) hover about two inches above the dark water surface, not touching it. One drop of water is falling from the hem of her shorts. The bulb reflection trembles under her sole. FRAME NO-TEXT
```
**Nano Banana (เฟรมจบ → `shots/S13_end.png`)** แก้จากเฟรมเริ่มในแชตเดิม
```
Edit this image: remove the foot and leg completely, leaving only expanding ripple rings on the water where the drop fell. Keep everything else exactly the same.
```
**Kling** · เฟรมเริ่ม S13 + เฟรมจบ S13_end · 5 วินาที (บีบให้พอดีช็อตด้วย `clip_fit`)
```
The single drop falls and makes ripple rings; the foot slowly pulls back up and out of the frame without ever touching the water. Static camera. KLING-STYLE
```
Negative เพิ่ม: `foot touching water, splash`

#### S14 · 45.8–49.2 · 🖼 (กล้องถอยออก)
**Nano Banana** แก้จากภาพ S01 ในแชตเดิม
```
Edit this image: in the upstairs windows of the other houses add tiny warm torch and candle glows (those families cut their power and moved upstairs). Shift the one lit ground-floor window and its reflection to a sickly orange-red so it feels threatening instead of cosy. Keep the composition and everything else exactly the same.
```
ถ้าข้ามภาพนี้ ตัวเรนเดอร์จะใช้ภาพ S01 ย้อมสีส้มแดงให้เอง

#### S15 · 49.2–51.8 · 🎬 กล้องเลื่อนลง ใช้เฟรมเริ่มและเฟรมจบ
**Nano Banana (เฟรมเริ่ม → `shots/S15.png`)** · Image 1 = `living_master`
```
STYLE. In the room from Image 1: a close view of the glowing ceiling bulb near the top of the frame, its electrical wire running down the cream wall toward a wall socket at the bottom of the frame. No people. FRAME NO-TEXT
```
**Nano Banana (เฟรมจบ → `shots/S15_end.png`)**
```
Same wall and art style as the previous image, one metre lower: the wire reaches the wall socket at the top of the frame, and below it the dark floodwater surface fills the lower two-thirds, reflecting the bulb, with the faint orange shape of the submerged power strip under the water. No people. Vertical 9:16. NO-TEXT
```
**Kling** · เฟรมเริ่ม S15 + เฟรมจบ S15_end · 3 วินาที
```
One smooth, slow camera tilt down from the glowing ceiling bulb, following the electrical wire down the wall past the socket, to the dark water surface reflecting the bulb. One continuous move. KLING-STYLE
```
ถ้าไม่ทำคลิปนี้ ตัวเรนเดอร์จะใช้ภาพ `S15.png` เลื่อนลงให้แทน

### ช่วง 6 — บทเรียน

#### S16 · 51.8–55.0 · 🖼 (กล้องถอยออก) ภาพนี้เป็นพื้นหลังของการ์ด 2 และ 3 ด้วย
**Nano Banana** · Image 1 = `baitoey_sheet`, Image 2 = `living_master`, Image 3 = S01
```
STYLE. Image 1 is BAITOEY, Image 2 is the room (now flooded), Image 3 is the art-style reference. A medium shot from a slightly low angle in mid-room: BAITOEY sits hugging her knees on a high stair step, feet dry, the yellow phone at her ear, looking up at the still-glowing ceiling bulb. Dark water fills the lower part of the frame. Relieved but still afraid. She is in the upper half of the frame. KEEP FRAME NO-TEXT
```

#### S17 · 55.0–59.6 · 🃏 การ์ด 2 (94% และกราฟแท่ง)

#### S18a · 59.6–60.8 · 🎬 ฉาก "ควรทำตั้งแต่แรก" พื้นแห้ง โทนสว่างกว่าฉากอื่นเล็กน้อย
**Nano Banana** · Image 1 = `living_master`, Image 2 = `baitoey_sheet`
```
STYLE, with a slightly brighter palette. The room from Image 1 with a completely DRY floor, before the flood. A close-up of BAITOEY's dry hands (skin tone and mint sleeve from Image 2) holding the fridge plug where it enters the orange power strip on the floor. FRAME NO-TEXT
```
**Kling** · 3 วินาที (`clip_fit`)
```
The dry hands pull the plug out of the orange power strip in one clean motion. Static camera. KLING-STYLE
```

#### S18b · 60.8–62.0 · 🎬
**Nano Banana** แก้จากภาพ S18a ในแชตเดิม
```
Edit this image: now both hands hold the unplugged orange power strip, lifting it toward a high wooden shelf on the wall. Keep the style, lighting and everything else the same.
```
**Kling** · 3 วินาที (`clip_fit`)
```
Both hands lift the orange power strip and set it down on the high shelf. Static camera. KLING-STYLE
```

#### S18c · 62.0–63.2 · 🎬 ใช้เฟรมเริ่มและเฟรมจบ
**Nano Banana (เฟรมเริ่ม → `shots/S18c.png`)** · Image 1 = S18a
```
STYLE, same brighter palette as Image 1. A close-up of a grey main breaker box on the wall, the main lever up, BAITOEY's dry hand resting on the lever. The room behind is lit by the warm ceiling bulb. FRAME NO-TEXT
```
**Nano Banana (เฟรมจบ → `shots/S18c_end.png`)**
```
Edit this image: the main lever is now pushed down and the room light is off; the scene is dark blue except for faint light from the window. Keep the composition and everything else exactly the same.
```
**Kling** · เฟรมเริ่ม S18c + เฟรมจบ S18c_end · 3 วินาที (`clip_fit`)
```
The hand pushes the main breaker lever down and the room light switches off. Static camera. KLING-STYLE
```

#### S19 · 63.2–66.5 · 🖼 (ตัวเรนเดอร์วาดเส้นประกากบาทจาก (0.33, 0.50) ไป (0.76, 0.27))
**Nano Banana** · Image 1 = `baitoey_sheet`, Image 2 = `living_master`
```
STYLE. Image 1 is BAITOEY, Image 2 is the room, flooded again (present time). A high-angle wide shot from the top of the stairs: BAITOEY sits on a high step with her back to the camera, at about 30% from the left and 50% from the top of the frame. Across the room on the far wall is the grey breaker box, at about 75% from the left and 27% from the top, separated from her by dark water. She does not go down. KEEP FRAME NO-TEXT
```

#### S20a · 66.5–70.0 · 🃏 การ์ด 3 (1130 / 1129 / 1669)
ตัวเรนเดอร์ใช้ภาพ S16 เบลอเป็นพื้นหลังให้เอง

### ช่วง 7 — ปิดท้าย

#### S20b · 70.0–72.4 · 🎬 (ตัวเรนเดอร์จางดำท้ายช็อตให้เอง)
**Nano Banana** · Image 1 = `baitoey_sheet`, Image 2 = S16
```
STYLE. Same room and art style as Image 2. A medium-wide shot: two warm rescue-team torch beams shine in through the open front door, crossing the wall and falling across BAITOEY (Image 1) sitting on the stairs. Rain easing outside. KEEP FRAME NO-TEXT
```
**Kling** · 3 วินาที (`clip_fit`)
```
Two warm torch beams sweep in through the open front door, across the wall and onto the woman sitting on the stairs; she slowly turns her head toward the light. Light rain outside. KLING-STYLE
```

---

## สรุปไฟล์ที่ต้องได้

| โฟลเดอร์ | ไฟล์ |
|---|---|
| `refs/` | baitoey_sheet, mom_sheet, uncle_som_sheet, living_master, alley_master |
| `shots/` | S01, S02, S03, S04, S05, S06, S07a, S07b, S09, S10, S11, S12, S13, S13_end, S14 (ไม่บังคับ), S15, S15_end, S16, S18a, S18b, S18c, S18c_end, S19, S20b |
| `clips/` (Kling) | S02, S07a, S10, S11, S12, S13, S15, S18a, S18b, S18c, S20b รวม 11 คลิป |

วางไฟล์ครบแล้วสั่งเรนเดอร์ด้วย `python3 ai-drama/tools/render_scene.py ai-drama/scene01/scene.json` ช็อตไหนยังไม่มีไฟล์ ตัวเรนเดอร์จะใช้ภาพแทนชั่วคราว ส่งเป็นชุดๆ ได้ ไม่ต้องรอครบ

## เสียง

ใช้บทพากย์จาก `02_fable_script.md` ส่วน D ตั้งชื่อไฟล์ตามเลขซับแถวแรกของแต่ละประโยค เช่น `vo/01.mp3`, `vo/06.mp3`, `vo/20.mp3` แล้วใส่ `"audio": {"vo_dir": "vo"}` ใน scene.json

ถ้าเปิดเสียงในตัวของ Kling ไว้ ตัวเรนเดอร์จะตัดเสียงนั้นทิ้งอยู่แล้ว
