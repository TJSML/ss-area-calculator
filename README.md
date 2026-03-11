# Area Calculator — Windows Desktop App
**by SATJA v1.0**

โปรแกรมคำนวณขนาดพื้นที่ รองรับ SHP, KML, GeoJSON

---

## วิธี Build เป็น Windows Installer (.exe)

### สิ่งที่ต้องมี
- **Node.js** v18+ — ดาวน์โหลดที่ https://nodejs.org
- **Windows 10/11** (64-bit)
- Internet connection (สำหรับ download Electron ครั้งแรก ~100MB)

### ขั้นตอน
1. แตกไฟล์ ZIP นี้ไปยังโฟลเดอร์ใดก็ได้
2. ดับเบิลคลิก **`build.bat`**
3. รอประมาณ 3-5 นาที (download Electron + build)
4. ไฟล์ installer จะอยู่ในโฟลเดอร์ **`dist/`**
   - ชื่อไฟล์: `Area Calculator Setup 1.0.0.exe`

### หรือรันด้วย Command Prompt
```
npm install
npm run dist
```

---

## โครงสร้างไฟล์
```
area-calculator-app/
├── index.html       ← ตัวโปรแกรมหลัก
├── main.js          ← Electron main process
├── package.json     ← config + build settings
├── build.bat        ← build script สำหรับ Windows
├── build/
│   ├── icon.ico     ← icon สำหรับ Windows
│   └── icon.png     ← icon 512x512
└── dist/            ← ไฟล์ installer output (หลัง build)
```

---

## หลังติดตั้ง
- โปรแกรมจะอยู่บน **Desktop** และ **Start Menu**
- ถอนการติดตั้งผ่าน Windows Settings → Apps → Area Calculator
