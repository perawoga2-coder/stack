# STACK — 1-CORE (โครงหลัก)
> ตัดสินใจแล้ว ใช้แล้ว ใช้ทุกครั้ง **ไม่ต้องอ่านตอนทำงานส่วนอื่น** แก้เมื่อเจ้าของสั่งย้ายจาก 3-NEXT เท่านั้น
> รายละเอียดเต็ม (อ่านเมื่อจำเป็นจริง): `.claude/skills/makerhip-working-rules/DECISIONS.md`, `CLAUDE.md`, `stack/app/docs/MANUAL.md`, `stack/docs/PROTOCOL.md`

## ตัวตนและการปล่อย
- เฟิร์มแวร์ FM-1 (C, unity build บน fm1-base); repo perawoga2-coder/stack; สาขาหลัก ccr-94587bba-xqg4fh (ห้าม push main)
- รหัส FM-1_34 ห้ามเปลี่ยน; เลขรุ่นอยู่ที่เดียว `stack/VERSION`; ขึ้นรุ่นใหม่ทุก build ที่ส่งเจ้าของ
- อยู่ใน Firmware Hub แล้ว; การ์ด `fmhub.json` + `stack/docs/card.png`; ปุ่ม play = /stack/emu/
- release: เจ้าของสร้างบนเว็บ GitHub (tag vX.YY-beta, target สาขา ccr) → สั่ง stack-firmware.yml หนึ่งครั้ง → แก้เลขรุ่นการ์ดที่เว็บ Maker Hip (repo Fm1sampa)
- ขนาดภาพเครื่องต้องไม่เกินช่องแอป 581 564 B; ห้าม size_t ในโค้ดแอป; ฟอนต์ใหญ่ = FONT_M

## ปุ่มที่เจ้าของออกแบบ (ล็อก)
- TRACKS K1–K4: PITCH, FILTER, DECAY, LEVEL; SEQ: K4 เลือกหน้าสเต็ป 1–4
- REC: อัดทันที; ค้าง 5 วิ ลบทั้งลูป; GLO ค้าง แล้วกด OCT- = ลบชั้นล่าสุด (ทันที ไม่ขึ้นข้อความ)
- GLO: K1 BLUETOOTH, K2 PLAY MODE (CHAIN/PAGE), K3 LENGTH, K4 PERFORM LATCH; REC ในหน้านี้ = DISCONNECT
- FX เปิดตอนปล่อย; FX ค้าง + คีย์ดำ 1–4 = กระโดดหน้า (CHAIN); SEL ค้าง = PERFORM; FX หน้า 2 = EQ ต่อแทร็ก
- HOME ค้าง = หน้าเห็ด; SAVE เก็บเพลง 4 หน้า, ค้าง 2 วิ ล้าง; SELECT = TEMPO
- ลูปเดียว 8 วิ ADPCM สลับแทร็ก 8 ↔ 7 อัตโนมัติ; อัดพร้อมเอฟเฟกต์แทร็ก (ไม่รวม PERFORM)

## เสียงและภาพ
- แจกได้: Rock kit, FM bank, Maker Bank renders; **ไม่แจก** เสียงพูดที่เจ้าของอัดเอง (MY)
- ภาพ: ลอกได้แค่สไตล์ ไม่ลอกงาน/ตัวคนอื่น

## ด่านตรวจ (ทุกการเปลี่ยน, ตามลำดับ)
บั๊ก→เทสตกก่อน / เทสตัวจำลองทุกชุด + mirror_check / เทียบ WAV รุ่นก่อน / ไม่มี size_t / code-review / เล่นในตัวจำลองเว็บ / commit+push รอ CI / รายงานพร้อมลิงก์ test/
(คำสั่งเต็มอยู่ใน CLAUDE.md หัวข้อ The gates)

## ห้ามเด็ดขาด
- ห้ามบอกให้ลงรุ่นเก่าทับรุ่นใหม่; ห้ามใส่ token/รหัส/กุญแจในไฟล์/commit/ข้อความ; ห้ามส่งข้อมูลส่วนตัวเจ้าของออก
