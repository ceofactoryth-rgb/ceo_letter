# AI Drama — สายการผลิตละครสั้น "ถ้าคุณ…" (9:16)

## ทีมและหน้าที่

| ลำดับ | โมเดล | บทบาท | ไฟล์ที่ได้ |
|---|---|---|---|
| 0 | Opus | ถอดสไตล์จากคลิปตัวอย่าง | `00_style_reference.md` |
| 1 | Sonnet | วิจัย ตรวจข้อเท็จจริง เสนอเรื่อง ทำไบเบิลตัวละครและฉาก | `sceneXX/01_sonnet_brief.md` |
| 1b | Opus | อนุมัติเรื่องและสั่งแก้ (โน้ตผู้กำกับ) | `sceneXX/01b_opus_director_notes.md` |
| 2 | Fable | เขียนบทรายช็อต ซับ และสคริปต์เสียงพากย์ | `sceneXX/02_fable_script.md` |
| 3 | Opus | ตรวจบท ทำช็อตลิสต์ พรอมต์ภาพและวิดีโอ แผนตัดต่อ | `sceneXX/03_opus_review.md`, `04_shotlist_prompts.md`, `scene.json` |
| 4 | Opus | เรนเดอร์ animatic หรือวิดีโอจริงด้วย `tools/render_scene.py` | `sceneXX/render/` |

ถ้าขั้น 3 ไม่ผ่าน Opus จะส่งงานกลับไปแก้ที่ขั้น 1 หรือ 2 วนจนได้ครบ 1 ฉาก

## วิธีใส่ภาพและคลิปจริง

ตัวเรนเดอร์เลือกแหล่งภาพของแต่ละช็อตตามลำดับนี้

1. `sceneXX/clips/S01.mp4` คือคลิปที่ได้จาก image-to-video (เช่น Kling, Veo, Runway, Hailuo)
2. `sceneXX/shots/S01.png` คือภาพนิ่ง ตัวเรนเดอร์จะเคลื่อนกล้องแบบ Ken Burns ให้เอง
3. ถ้าไม่มีทั้งสองอย่าง จะขึ้นภาพแทนชั่วคราวแบบ animatic พร้อมคำบรรยายช็อต

ช็อตที่เป็นการ์ดข้อมูลไม่ต้องใช้ภาพ AI เพราะตัวเรนเดอร์วาดการ์ดให้เอง

คลิปจาก Kling มักยาวกว่าช็อต (3–15 วินาที) ตั้งค่าต่อช็อตใน `scene.json` ได้ดังนี้
- ค่าปกติ: ใช้ช่วงต้นคลิปตามความยาวช็อต ถ้าคลิปสั้นกว่าช็อตจะค้างเฟรมสุดท้าย
- `"clip_start": 1.5` เลื่อนจุดเริ่มเข้าไปในคลิป 1.5 วินาที
- `"clip_speed": 2.0` เล่นเร็วขึ้น 2 เท่า
- `"clip_fit": "fit"` บีบทั้งคลิป (นับจาก `clip_start`) ให้พอดีความยาวช็อต
- `"caption_shade": true` ทำแถบมืดจางๆ หลังซับ ใช้กับช็อตพื้นสว่างที่ซับสีเหลืองหรือขาวอ่านยาก (ใส่ตัวเลข 0–1 เพื่อกำหนดความเข้มได้)

### กราฟิกที่ตัวเรนเดอร์วาดทับภาพ (`overlays`)

โมเดลภาพเขียนตัวอักษรไทยและตัวเลขไม่ได้ จึงให้ตัวเรนเดอร์วาดแทน พิกัดเป็นสัดส่วนของภาพ (0–1) ทุกรายการใส่ `"t0"` และ `"t1"` (วินาทีนับจากต้นช็อต) เพื่อให้ขึ้นเฉพาะช่วงนั้นได้

| ชนิด | ใช้ทำอะไร | ตัวอย่าง |
|---|---|---|
| `tag` | ป้ายชื่อตัวละคร | `{"type": "tag", "text": "แม่", "at": [0.5, 0.2]}` |
| `dashed_x` | เส้นประกากบาท "ห้ามไป" | `{"type": "dashed_x", "from": [0.34, 0.56], "to": [0.49, 0.38]}` |
| `text` | ตัวหนังสือบนจอโทรศัพท์ ชื่อสาย เบอร์โทร (`size` เทียบกับความกว้างภาพ, `font` bold/semi/med, `box` ใส่พื้นหลัง) | `{"type": "text", "text": "1669", "at": [0.5, 0.3], "size": 0.08, "box": true}` |
| `clock` | นาฬิกาดิจิทัล หมุนจากเวลาหนึ่งไปอีกเวลาในช่วง `roll` (ระหว่างหมุนเป็นสีเหลือง) | `{"type": "clock", "at": [0.5, 0.25], "from": "17:34", "to": "16:00", "roll": [2.0, 3.0]}` |
| `rect`, `dot` | แท่งสีหรือจุดสีเรียบๆ | `{"type": "dot", "at": [0.5, 0.88], "r": 0.04, "color": "red"}` |
| `edge` | สีไล่เข้ามาจากขอบภาพ เช่นสีแดงเลือดหมูตอนอันตราย | `{"type": "edge", "color": "maroon", "strength": 0.6}` |
| `wash` | แสงสีกะพริบสลับ เช่นไฟรถพยาบาลแดงสลับฟ้า (`box` จำกัดบริเวณ ขอบจางเอง) | `{"type": "wash", "colors": ["red", "blue"], "period": 0.7, "alpha": 0.3, "box": [0.4, 0, 1, 1]}` |

สีใช้ชื่อ (white, yellow, red, green, maroon, cream, ink, black, blue, cold) หรือ `[r, g, b, a]`

### การ์ดข้อมูล (`card`)

- `title`, `big`, `body`, `rows`, `bars`, `source`, `tag` ตามเดิม ใส่ `\n` หรือเว้นวรรคตรงจุดที่อยากให้ขึ้นบรรทัดใหม่ เพราะภาษาไทยไม่มีช่องว่างระหว่างคำ
- `"reveal": [1.8, 3.6]` ให้ย่อหน้าที่ 2, 3 ของ `body` (แยกด้วย `\n`) ค่อยๆ ขึ้นตามเวลานั้น
- `"count_up": true` ตัวเลขแรกใน `big` นับขึ้นจาก 0
- `"compact": true` แถวใน `rows` เตี้ยลง ใช้กับรายการยาว เช่น 6 แถว และใส่ `"hl_at": 1.0` ที่แถวไหนก็ได้ให้แถวนั้นมีแถบเน้นสีขึ้นตามเวลา
- `bars` ใส่ `"show_value": false` เพื่อซ่อนตัวเลข % และ `"bar_time": 4.0` ที่การ์ดเพื่อให้แถบวิ่งช้าลง

เสียงกำหนดใน `scene.json` ที่ `audio.vo`, `audio.music` และ `audio.sfx` ซึ่งเป็นไฟล์ยาวเต็มไทม์ไลน์

ถ้าเสียงพากย์แยกเป็นไฟล์ละประโยค ให้ใส่ `audio.vo_dir` แล้วตั้งชื่อไฟล์ตามเลขซับ เช่น `vo/06.mp3` ตัวเรนเดอร์จะวางไฟล์นั้นตรงเวลาเริ่มของซับแถวที่ 6 ให้เอง

```bash
python3 ai-drama/tools/render_scene.py ai-drama/scene01/scene.json              # 1080x1920 เต็ม
python3 ai-drama/tools/render_scene.py ai-drama/scene01/scene.json --temp-audio # ใส่เสียงฝนชั่วคราว
python3 ai-drama/tools/render_scene.py ai-drama/scene01/scene.json --no-en      # ซับไทยอย่างเดียว
```

ผลลัพธ์อยู่ใน `render/`
- วิดีโอ `.mp4`
- `captions.ass` สำหรับนำไปแก้ใน Aegisub
- `subtitles_th.srt` และ `subtitles_en.srt` สำหรับ CapCut หรือ TikTok
- `storyboard.jpg`

## สร้างภาพด้วย Nano Banana ผ่าน Gemini API

ภาพอ้างอิงตัวละครและฉากที่อนุมัติแล้วอยู่ใน `sceneXX/refs/` ส่วนคีย์ Gemini ให้ใส่เป็น Network secret ของ environment (host `generativelanguage.googleapis.com`, header `x-goog-api-key`, ไม่มี prefix) หรือตั้งตัวแปร `GEMINI_API_KEY`

บัญชีฟรีของ Gemini API มีโควตาสร้างภาพเป็น 0 ต้องเปิด billing ก่อนใช้งาน

```bash
python3 ai-drama/tools/gen_image.py --list    # ดูรุ่นภาพที่คีย์ใช้ได้
cd ai-drama/scene01
python3 ../tools/gen_image.py --prompt-file p.txt --ref refs/baitoey_sheet.png --ref refs/living_master.png \
    --aspect 9:16 --size 2K --out shots/S03.png
```

ใส่ `--ref` ตามลำดับเดียวกับที่พรอมต์เรียก "Image 1, Image 2, …" ส่วนรุ่นตั้งต้นคือ Nano Banana Pro (`gemini-3-pro-image`) ถ้าต้องการรุ่นอื่นให้เปลี่ยนด้วย `--model`

ฟอนต์ที่ใช้คือ Kanit (SIL Open Font License) อยู่ใน `tools/fonts/`
