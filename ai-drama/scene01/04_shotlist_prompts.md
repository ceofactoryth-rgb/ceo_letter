# 04 — ช็อตลิสต์และพรอมต์ภาพ/วิดีโอ scene01 (Opus)

ใช้ได้กับเครื่องมือสร้างภาพหลายตัว ตัวที่แนะนำที่สุดคือเครื่องมือที่รับภาพอ้างอิงตัวละครได้ เช่น Nano Banana (Gemini), Midjourney v7 (`--oref`) หรือ Kling Elements

ทุกพรอมต์เป็นภาษาอังกฤษ เพราะโมเดลภาพเข้าใจภาษาอังกฤษได้แม่นที่สุด

## ขั้นตอน

1. **ขั้น 0: สร้างภาพอ้างอิงก่อน** มีแผ่นตัวละคร 3 แผ่นและภาพหลักของฉาก 2 ภาพ (ดูหัวข้อ "ขั้น 0") แล้วใช้เป็นภาพอ้างอิงในทุกช็อต หน้าตาตัวละครจะได้ไม่เพี้ยน
2. **ขั้น 1: สร้างภาพนิ่งทีละช็อต**
   - พรอมต์แต่ละช็อตประกอบจาก `STYLE` + ไบเบิลตัวละครหรือฉาก + รายละเอียดช็อต
   - บันทึกเป็น `scene01/shots/<ID>.png` เช่น `shots/S07a.png`
3. **ขั้น 2: แปลงภาพเป็นวิดีโอ** เฉพาะช็อตที่มีป้าย 🎬
   - ใช้ภาพจากขั้น 1 เป็นเฟรมแรก แล้วใส่ Motion prompt
   - บันทึกเป็น `scene01/clips/<ID>.mp4`
   - ช็อตที่ไม่มีป้าย 🎬 ให้ใช้ภาพนิ่ง ตัวเรนเดอร์จะเคลื่อนกล้องให้เอง
4. **ขั้น 3: เรนเดอร์** ด้วยคำสั่ง `python3 ai-drama/tools/render_scene.py ai-drama/scene01/scene.json` ถ้าป้ายชื่อตัวละครไม่ตรงหัว ให้ปรับค่า `overlays[].at` ใน `scene.json` (ค่าเป็นสัดส่วน 0–1 ของความกว้างและความสูงจอ)

## ข้อห้ามสำหรับทุกภาพ

- **ห้ามมีตัวอักษรในภาพ** ป้ายชื่อ การ์ด และซับ ตัวเรนเดอร์ใส่ให้เอง
- **เว้นแถบกลางจอไว้** ช่วงความสูงประมาณ 58–68% คือที่ของซับ อย่าวางหน้าตัวละครหรือของสำคัญไว้ตรงนั้น
- **ห้ามภาพคนถูกไฟดูด ห้ามเลือด และห้ามคนล้ม**

---

## บล็อกที่ใช้ซ้ำ

### STYLE (ใส่หน้าทุกพรอมต์)
```
Flat 2D vector illustration, minimalist geometric characters with tiny dot eyes and no mouth, slender limbs, soft gradient shading, muted desaturated palette, subtle film grain, heavy dark vignette, cinematic composition, soft depth of field, vertical 9:16 frame, no text, no letters, no watermark, no logo
```

### NEGATIVE (ใส่ในช่อง negative หรือใช้ `--no` ของ Midjourney)
```
photorealistic, 3D render, anime, chibi, big eyes, mouth, lips, text, letters, captions, watermark, logo, extra fingers, extra limbs, gore, blood, injured person, electrocution, lightning bolts, oversaturated colors
```

### ตัวละคร (จากบรีฟ Sonnet ห้ามแก้คำ)

- **BAITOEY:** young Thai woman about 24, slim narrow build, shoulder-length straight black hair (#1A1A22) with a short blunt fringe, simple geometric face with two small dot eyes and no mouth, oversized pale mint-green t-shirt (#A9D6C4), dark grey knee-length shorts (#3A3F4B), bare feet, smartphone with a yellow case (#F2C14E)
- **MOM:** Thai mother about 52, short permed dark brown hair (#3B2A22) with a few grey strands, round simple face with two small dot eyes and no mouth, faded dusty-rose floral blouse with cream flowers (#C98A8A, #F3E6C9), plain dark sarong skirt (#4A3A34), small gold necklace, old smartphone held to her ear, medium soft build
- **UNCLE SOM:** Thai neighbor man about 60, balding with short grey-white hair on the sides (#C9C9C9), simple geometric face with two small dot eyes and no mouth, faded navy sleeveless undershirt (#2F3C5E), checkered teal-and-grey cloth sarong (#4F7F86), small torch flashlight with a warm beam, stocky build

### ฉาก

- **LIVING:** narrow Thai row-house living room at night, cream-beige walls (#CFC4AE) in the dim, small old refrigerator and a stack of cardboard boxes against the wall, an orange extension power strip (#E58A3C) on the floor near the fridge with the fridge plug connected, wooden staircase on the right leading up to the second floor, one weak warm ceiling bulb (#E7A35A), overall deep navy shadows (#1B2440)
- **ALLEY:** flooded narrow Thai soi at night, dark murky teal-brown water (#2D4147) covering the road like a mirror, rows of two-storey shophouses on both sides, light rain streaks, deep navy sky (#1B2440), pale grey mist
- **KITCHEN:** small Thai home kitchen at night, warm orange light (#E7A35A), wooden table with a rice cooker and a thermos, rattan baskets on shelves, red-and-cream checkered tablecloth (#8E2B2B, #F3E6C9), a wall clock

---

## ขั้น 0 — ภาพอ้างอิง (สร้างก่อน)

| ไฟล์ | พรอมต์ (ต่อท้าย STYLE) | สัดส่วน |
|---|---|---|
| `refs/baitoey_sheet.png` | Character turnaround sheet of BAITOEY: front view, three-quarter view, side view, back view, and sitting hugging knees, evenly spaced on a plain warm cream background, consistent proportions, full body | 16:9 |
| `refs/mom_sheet.png` | Character turnaround sheet of MOM: front, three-quarter, side views, holding phone to ear in one pose, plain warm cream background, full body | 16:9 |
| `refs/uncle_som_sheet.png` | Character turnaround sheet of UNCLE SOM: front, three-quarter, side views, one pose leaning and pointing a torch, plain warm cream background, full body | 16:9 |
| `refs/living_master.png` | LIVING, wide establishing view from the top of the staircase, ground floor dry, no characters | 9:16 |
| `refs/alley_master.png` | ALLEY, wide eye-level view down the middle of the soi, no characters | 9:16 |

> Midjourney: เพิ่ม `--oref <url ของแผ่นตัวละคร> --ow 100` ในช็อตที่มีตัวละคร
> Nano Banana: แนบแผ่นตัวละครและภาพหลักของฉาก แล้วขึ้นต้นด้วย "Using the attached character sheet and set image, …"

---

## ขั้น 1–2 — รายช็อต

ป้ายประเภทช็อต:
- 🖼 = ภาพนิ่ง ตัวเรนเดอร์เคลื่อนกล้องให้เอง
- 🎬 = ควรทำ image-to-video
- 🃏 = การ์ดที่ตัวเรนเดอร์วาดเอง ไม่ต้องสร้างภาพ

### ช่วง 1 — ฮุก

**S01 · 0.0–3.2 · 🖼 push-in ช้า**
```
STYLE, ALLEY. Wide eye-level shot from the middle of the flooded soi at 1 a.m. Every house is completely dark except ONE house on the left side whose ground-floor window glows warm orange (#E7A35A); that glow makes a long reflection on the still water. Light rain. No people. Lonely, quiet mood. The lit window sits in the upper-left third of the frame.
```

**S02 · 3.2–7.2 · 🎬**
```
STYLE, LIVING. Extreme low floor-level close-up looking at the gap under the front door. Murky green-teal water seeps in under the door and spreads across dry floor tiles toward the camera. Out of focus at the right edge: the tip of an orange power strip lying on the floor. The ceiling bulb reflects on the thin water. Static camera.
```
Motion: `thin floodwater slowly seeps under the door and spreads toward the camera, gentle ripples, bulb reflection wobbles, static camera, no new objects, keep flat 2D vector style`

### ช่วง 2 — ปูเรื่อง

**S03 · 7.2–9.4 · 🖼 static**
```
STYLE, LIVING, BAITOEY. Medium-wide shot from a corner of the room. BAITOEY stands halfway up the wooden staircase (upper-right of frame) carrying a cardboard box, phone pinched between ear and shoulder. Below: the old fridge, stacked boxes, and the orange power strip on the floor beside the fridge. A thin sheet of water covers part of the floor but has not reached the power strip. Dim orange ceiling light.
```

**S04 · 9.4–12.9 · 🖼 push-in ช้า**
```
STYLE, KITCHEN, MOM. Eye-level medium shot. MOM stands beside the wooden table with the rice cooker and thermos, phone at her ear, other hand resting on the table, worried but calm. Warm orange glow, a contrast to the cold blue scenes. MOM is in the center-upper half of the frame.
```

**S05 · 12.9–15.9 · 🖼 push-in ช้า (ช็อตเบาะแส: ห้ามทำให้เด่นเกินไป)**
```
STYLE, LIVING. Low floor-level close-up of the fridge base and the orange power strip lying on the floor, the fridge plug inserted, a tiny red power-switch light glowing. The edge of a thin sheet of water creeps toward the power strip, about a palm's width away. Background softly blurred: BAITOEY's bare feet on a dry stair step, well above the floor.
```

**S06 · 15.9–19.1 · 🖼 static**
```
STYLE, LIVING + ALLEY. Over-the-shoulder shot from behind BAITOEY on the stairs, looking out through a window at the soi: all neighbouring houses are pitch dark, only rooftop silhouettes and rain streaks. On the window glass floats a warm orange reflection of her own ceiling bulb. Warm rim light on her hair and shoulder. False sense of comfort.
```

### ช่วง 3 — ไต่ระดับ

**S07a · 19.1–21.3 · 🎬**
```
STYLE, LIVING. High-angle shot from the top of the staircase looking down at the whole ground floor, now fully flooded with murky green-teal water. A flip-flop and a plastic basin float. The power strip is submerged, only a faint orange shape beside the fridge. BAITOEY stands on the third step from the bottom, feet dry, small in the frame (lower-right).
```
Motion: `a long dark shape glides under the water surface past the stairs, the ceiling bulb flickers once, ripples spread, the woman flinches, slow camera, keep flat 2D vector style`

**S07b · 21.3–24.5 · 🖼 push-in**
```
STYLE, LIVING, BAITOEY. Medium half-body shot of BAITOEY on the stairs, head snapping toward a dark back door off-frame left, flickering bulb light on her face, tense. Dark water fills the bottom of the frame. Her face is in the upper half of the frame.
```

**S08 · 24.5–28.1 · 🃏 การ์ด 1 (15 ซม.)** ใช้ภาพ S07a เบลอเป็นพื้นหลังอัตโนมัติ

**S09 · 28.1–31.7 · 🖼 push-in ช้า**
```
STYLE, ALLEY, UNCLE SOM. POV from the stairs through the open front door: the dark door frame is a foreground silhouette. Outside, the soi water is perfectly still like a mirror, a plastic bag floating motionless. Across the soi, UNCLE SOM's house is dark except a warm torch beam moving in an upstairs window, his silhouette faintly visible. The window is in the upper-middle of the frame.
```

**S10 · 31.7–34.3 · 🎬**
```
STYLE, LIVING. Side low close-up of the last dry wooden stair step and the water surface just below it. BAITOEY's bare foot lifts off the step and lowers toward the water; the shaky reflection of the ceiling bulb on the water. The foot is still in mid-air, NOT touching the water.
```
Motion: `the bare foot slowly lowers toward the water but stops just above it, never touching, bulb reflection trembles, static camera`

### ช่วง 4 — หันเห

**S11 · 34.3–37.5 · 🎬**
```
STYLE, ALLEY, UNCLE SOM. Medium shot of UNCLE SOM leaning out of his upstairs window across the soi, one hand raised in a stop gesture, the other pointing his torch straight at the camera; the warm beam cuts through the rain and flares the frame. His house has no electric light at all.
```
Motion: `old man waves his hand urgently in a stop gesture, torch beam swings toward camera causing a soft flare, rain falls, slight handheld shake`

**S12 · 37.5–41.3 · 🎬 (ภาพค้างที่ 40.5 ตัวเรนเดอร์ทำให้เอง)**
```
STYLE, LIVING. Underwater close-up: the orange power strip submerged beside the fridge base, its red switch light still on. One tiny blue-white spark at a single socket, small bubbles rising, ceiling light shimmering through the water surface. Dark maroon (#8E2B2B) vignette at the edges. No people.
```
Motion: `one small blue-white spark flickers at a socket, tiny bubbles rise, light shimmers through the surface, slow push in`

### ช่วง 5 — หักมุม

**S13 · 41.3–44.7 · 🎬 (แฟลชขาวตอนต้นช็อต ตัวเรนเดอร์ทำให้เอง)**
```
STYLE, LIVING. Extreme close-up at water level from the side: BAITOEY's toes hover about two inches above the water surface, not touching. One drop of water falls from her shorts and makes a ring of ripples. The bulb reflection trembles under her sole.
```
Motion: `a single drop falls and ripples, then the foot pulls back up out of frame onto the dry step, never touching the water`

**S14 · 44.7–48.1 · 🖼 pull-out** ถ้าไม่สร้างภาพนี้ ตัวเรนเดอร์จะใช้ภาพ S01 ย้อมสีส้มแดงให้เอง

ถ้าจะสร้างเอง ให้เป็นภาพแก้ไขจาก S01:
```
Edit of S01, identical composition: add tiny warm torch and candle glows in the upstairs windows of the other houses (they cut their power and moved upstairs). Shift BAITOEY's lit window and its reflection to a sickly orange-red so it feels threatening instead of cosy.
```

**S15 · 48.1–50.7 · 🖼 pan-down (สร้างภาพทรงสูง 1:2 หรือ 9:21)**
```
STYLE, LIVING. Tall vertical composition, top to bottom: the glowing ceiling bulb, its electrical wire running down the cream wall, past a wall socket, down to the dark water surface where the bulb is reflected and the faint orange shape of the submerged power strip lies below. No people.
```

### ช่วง 6 — บทเรียน

**S16 · 50.7–53.9 · 🖼 pull-out** (ภาพนี้เป็นพื้นหลังของการ์ด 2 และ 3 ด้วย)
```
STYLE, LIVING, BAITOEY. Medium shot, slight low angle from mid-room: BAITOEY sits hugging her knees on a high stair step, feet dry, yellow phone at her ear, looking up at the still-glowing ceiling bulb. Dark water fills the lower half of the frame. Relieved but still afraid. She is in the upper half of the frame.
```

**S17 · 53.9–58.5 · 🃏 การ์ด 2 (94% และกราฟแท่ง)**

**S18a · 58.5–59.7 · 🎬** (ฉาก "ควรทำตั้งแต่แรก" พื้นแห้ง โทนสว่างกว่าฉากอื่นเล็กน้อย)
```
STYLE, LIVING with a DRY floor, slightly brighter palette. Close-up of BAITOEY's dry hands pulling the fridge plug out of the orange power strip on the floor.
```
Motion: `dry hands pull the plug out of the power strip in one clean motion, static camera`

**S18b · 59.7–60.9 · 🎬**
```
STYLE, LIVING with a DRY floor, slightly brighter palette. Close-up of BAITOEY's hands lifting the orange power strip and placing it on a high wooden shelf.
```
Motion: `hands lift the power strip up onto a high shelf, static camera`

**S18c · 60.9–62.1 · 🎬**
```
STYLE, LIVING with a DRY floor. Close-up of a grey main breaker box on the wall, BAITOEY's dry hand pushing the main lever down; the room light behind is about to go out.
```
Motion: `hand pushes the main breaker lever down, the room light switches off`

**S19 · 62.1–65.4 · 🖼 static** (ตัวเรนเดอร์วาดเส้นประกากบาทจากใบเตยไปที่ตู้ ถ้าตำแหน่งไม่ตรง ให้ปรับ `from` และ `to` ใน scene.json)
```
STYLE, LIVING, BAITOEY. High-angle wide shot from the top of the stairs: present time, the ground floor flooded. BAITOEY sits on a high step with her back to the camera (lower-left area of the frame, around 30% from left, 50% from top). Across the room, on the far wall, the grey breaker box (upper-right, around 75% from left, 27% from top), separated from her by water. She does not go down.
```

**S20a · 65.4–68.9 · 🃏 การ์ด 3 (1130 / 1129 / 1669)** ใช้ภาพ S16 เบลอเป็นพื้นหลัง

### ช่วง 7 — ปิดท้าย

**S20b · 68.9–70.8 · 🎬 (ตัวเรนเดอร์จางดำท้ายช็อตให้เอง)**
```
STYLE, LIVING, BAITOEY. Medium-wide shot: two rescue-team torch beams sweep in through the open front door, crossing the wall and falling on BAITOEY on the stairs; she turns toward the light. Rain easing outside.
```
Motion: `two torch beams sweep in from the doorway across the wall and onto the woman, she turns her head toward the light`

---

## เสียง (TTS และ SFX)

- **บทพากย์** อยู่ใน `02_fable_script.md` ส่วน D
- **TTS ภาษาไทยที่ใช้ได้** เช่น ElevenLabs (multilingual) หรือ Botnoi Voice ใช้เสียงผู้บรรยายชายทุ้ม 1 เสียง และแยกเสียงใบเตย แม่ และลุงสม
- **เสียงแม่ในช่วง 4** (S12) ใส่ฟิลเตอร์ลำโพงโทรศัพท์ (band-pass 300–3400 Hz)
- **วิธีวางไฟล์เสียงลงไทม์ไลน์**
  - **ง่ายที่สุด:** ตั้งชื่อไฟล์ตามเลขซับแถวแรกของแต่ละประโยค เช่น `vo/01.mp3`, `vo/06.mp3`, `vo/20.mp3` แล้วใส่ `"audio": {"vo_dir": "vo"}` ใน scene.json ตัวเรนเดอร์จะวางแต่ละไฟล์ตรงเวลาเริ่มของซับแถวนั้นให้เอง
  - **อีกทาง:** รวมเป็นไฟล์เดียวที่ตรงไทม์ไลน์ 70.8 วินาที แล้วใส่ `"vo": "vo.wav"`
- **SFX และดนตรี** ดูคอลัมน์ "เสียง" ในส่วน B ของบท จุดที่สำคัญที่สุด:
  - เสียงตู้เย็นหึ่งต่อเนื่องตั้งแต่ S03 ถึง S12
  - เงียบสนิทช่วง 40.5–41.3
  - เสียงหึ่งหยุดเป็นครั้งแรกใน S18c
