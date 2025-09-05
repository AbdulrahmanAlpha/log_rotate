# 🔄 Log Rotation & Compression Script

A lightweight **Python automation tool** for rotating, compressing, and archiving logs.
Built for **DevOps, SRE, and CI/CD environments** to prevent disk usage issues from unbounded logs.

---

## 🚀 Features

* ✅ **Rotate logs** → renames `app.log` → `app-YYYYMMDD_HHMMSS.log`
* ✅ **Compress logs** → saves space by converting logs into `.gz` files
* ✅ **Archive logs** → moves compressed logs into a dedicated archive folder
* ✅ **Easy integration** → can run as a cron job, CI/CD pipeline step, or systemd timer
* ✅ **Extendable** → ready to integrate with **AWS S3** for cloud-based archiving

---

## 📂 Project Structure

```bash
log-rotation-script/
│── log_rotate.py     # Main Python script
│── README.md         # Documentation
```

---

## ⚙️ Configuration

Inside `log_rotate.py`, update these variables:

```python
LOG_DIR = "/var/log/myapp"          # Path to your logs
ARCHIVE_DIR = "/var/log/myapp/archive"  # Where compressed logs will be stored
LOG_FILE = "app.log"                # Log file name to rotate
```

---

## ▶️ Usage

### 1. Run manually

```bash
python3 log_rotate.py
```

### 2. Automate with cron (rotate daily at midnight)

```bash
0 0 * * * /usr/bin/python3 /path/to/log_rotate.py
```

### 3. Example output

```
[✔] Rotated log: app.log → app-20250904_173500.log
[✔] Compressed log: app-20250904_173500.log.gz
[✔] Archived log: /var/log/myapp/archive/app-20250904_173500.log.gz
[🎯] Log rotation, compression, and archiving complete.
```

---

## 💡 DevOps Use Cases

* 🛠 Rotate **Nginx/Apache logs** to prevent disk full issues
* 🔄 Automate **Jenkins pipeline logs** cleanup
* ☁️ Extend to **S3 upload** for centralized log storage
* 🔐 Keep logs archived for **audit & compliance**

---

## 📌 Next Steps (Future Enhancements)

* [ ] Add AWS S3 upload with boto3
* [ ] Add retention policy (delete archives older than X days)
* [ ] Add Slack/Email notification on rotation

---

## 👨‍💻 Author

**Abdulrahman A. Muhamad**
Entry-level **DevOps / DevSecOps Engineer** | Building real-world automation workflows 🚀

🔗 [GitHub](https://github.com/AbdulrahmanAlpha) | [LinkedIn](https://www.linkedin.com/in/abdulrahmanalpha)
