# Clock data

PM2.5 อุณหภูมิ และความชื้นของแพร่ สำหรับนาฬิกา LED

```
Air4Thai + Open-Meteo → GitHub Actions (ทุก 30 นาที) → data.json → คอมในบ้าน → นาฬิกา
```

- `update_data.py` ดึงข้อมูลและเขียน `data.json`
- `letsencrypt.pem` ใบรับรองตัวกลางที่เซิร์ฟเวอร์ Air4Thai ไม่ได้ส่งมา
- `.github/workflows/update.yml` ตั้งเวลารัน และ commit เมื่อค่าเปลี่ยน
- รันเอง: แท็บ **Actions** → **Update clock data** → **Run workflow**
- ดูค่าย้อนหลัง: ประวัติ commit ของ `data.json`

ลิงก์สำหรับใส่ใน `source_url`:
`https://raw.githubusercontent.com/<ชื่อผู้ใช้>/<ชื่อ repo>/main/data.json`

ที่มา: [Air4Thai](http://air4thai.pcd.go.th) กรมควบคุมมลพิษ และ [Open-Meteo](https://open-meteo.com) (CC BY 4.0)
