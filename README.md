# 🧵 แบบฝึกหัด: การประมวลผลพร้อมกันในโปรแกรมเครือข่าย
**Concurrent Network Programming**

| | |
|---|---|
| **รายวิชา** | Network Programming |
| **เสนอ** | ศิวกุล คุณสุข |
| **จัดทำโดย** | วีรภัทร สิทธิประเสริฐ รหัสนักศึกษา 6714952014 |

---

## 📌 สรุปแบบฝึกหัด

Repository นี้จัดทำขึ้นเพื่อส่งแบบฝึกหัดเรื่อง Concurrency ในเครือข่ายคอมพิวเตอร์ ประกอบด้วย 2 ส่วนหลัก:

1. **Multithreading** – ดาวน์โหลดข้อมูลพร้อมกันด้วยการแบ่ง Thread
2. **Asynchronous Programming** – ใช้ `asyncio` และ `aiohttp` ดึงข้อมูลแบบไม่บล็อกการทำงาน (Non-blocking I/O)

---

## 📁 โครงสร้างโปรเจกต์

```text
.
├── Multithreading/        # แบบฝึกหัดที่ 1
├── Asynchronous/          # แบบฝึกหัดที่ 2
└── project/               # แบบฝึกหัดที่ 3

```

- [📂 Multithreading](./Multithreading)
- [📂 Asynchronous](./Asynchronous)
- [📂 project](./project)

---

## ⚙️ วิธีติดตั้งและรันโปรแกรม

### 1. ติดตั้งไลบรารีที่จำเป็น

```bash
# สำหรับ Multithreading
pip install requests

# สำหรับ Asynchronous
pip install aiohttp
```

### 2. รันแบบฝึกหัดที่ 1 (Multithreading)

```bash
python Multithreading/Multithreading.py
```

### 3. รันแบบฝึกหัดที่ 2 (Asynchronous)

```bash
python Asynchronous/Asynchronous.py
```

---

## 📸 ผลการทำงานและคำอธิบาย

### 🔴 แบบฝึกหัดที่ 1: Multithreading

ใช้ไลบรารี `threading` เริ่มดาวน์โหลดหน้าเว็บหลาย URL พร้อมกัน โดยไม่ต้องรอให้งานก่อนหน้าเสร็จ

**ภาพผลลัพธ์การรัน**

<img width="815" height="445" alt="result_mt png" src="https://github.com/user-attachments/assets/cb60a40c-ca35-4ddf-b6b3-9152e1a9b9a6" />


> **คำอธิบาย:** จากภาพจะเห็นว่าข้อความ `Starting download` ของทุก URL ถูกพิมพ์ออกมาไล่เลี่ยกันทันที แสดงว่าแต่ละ Thread ทำงานขนานกันไปพร้อม ๆ กัน

### 🔵 แบบฝึกหัดที่ 2: Asynchronous Programming (Asyncio)

ใช้ `asyncio` และ `aiohttp` จัดการงานที่ต้องรอข้อมูลจากเครือข่าย โดยใช้ทรัพยากรน้อยกว่าการใช้ Thread

**ภาพผลลัพธ์การรัน**

<img width="1078" height="237" alt="result_async png" src="https://github.com/user-attachments/assets/5fae65a2-de43-4c71-82b3-36935c774efc" />


> **คำอธิบาย:** โปรแกรมรันหลายงานพร้อมกันภายใต้ Event Loop เพียงตัวเดียว ช่วยลดภาระหน่วยความจำและ CPU จึงมีประสิทธิภาพสูงกว่าเมื่อต้องรองรับ connection จำนวนมาก

---
### 🟢 แบบฝึกหัดที่ 3: Button Click Logger (Flask + Docker)

เว็บแอปพลิเคชันด้วย Flask ที่มีปุ่ม 5 ปุ่ม เมื่อมีผู้ใช้กดปุ่ม เซิร์ฟเวอร์จะบันทึกลงไฟล์ `log.txt` โดยรันอยู่ใน Docker container และใช้ `threading.Lock` ป้องกันการเขียนไฟล์พร้อมกัน

**โครงสร้างโฟลเดอร์**

```text
project/
├── app/
│   ├── templates/
│   │   └── index.html
│   ├── app.py
│   └── log.txt
├── Dockerfile
├── requirements.txt
└── users.py
```

**วิธีรัน** (PowerShell, รันในโฟลเดอร์ `project`)

```powershell
docker build -t button-click-logger .
docker run -d --name logger -p 5000:5000 -v "${PWD}\app:/app" button-click-logger
```

เปิดเบราว์เซอร์ที่ `http://localhost:5000` แล้วกดปุ่ม หรือจำลองผู้ใช้ 10 คน (คนละ 5 ครั้ง) ด้วย:

```powershell
python users.py
```

ตรวจสอบผล:

```powershell
Get-Content .\app\log.txt
```

**ส่วนโค้ดสำคัญ (Thread-safe logging)**

```python
log_lock = threading.Lock()

@app.route("/button_click", methods=["POST"])
def button_click():
    button = request.form.get("button")
    with log_lock:  # ป้องกันการเขียนไฟล์พร้อมกัน
        with open(LOG_PATH, "a", encoding="utf-8") as log_file:
            log_file.write(f"Button {button} clicked\n")
    return "Logged", 200
```

**ภาพผลลัพธ์การรัน**

<img width="983" height="440" alt="Screenshot 2026-12-11 121638" src="https://github.com/user-attachments/assets/ecd6dd31-3828-43a5-a2e6-0cce68a5544e" />

> **คำอธิบาย:** `users.py` ใช้ Multithreading จำลองผู้ใช้ 10 คนกดปุ่มพร้อมกัน ทุก request ได้สถานะ `200` และบันทึกลง `log.txt` ครบทุกบรรทัดโดยไม่ปนกัน เพราะ `threading.Lock` ทำให้ทีละ Thread เท่านั้นที่เขียนไฟล์ได้

---
