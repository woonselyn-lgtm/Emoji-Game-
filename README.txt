IVICT Photo Passport — deployment package
Deploy as a Python web service (e.g. Render). Build: pip install -r requirements.txt
Start: gunicorn app:app
No guest code is required. Set ADMIN_CODE to a strong secret. Anyone with the URL can view and upload photos; circulate internally only. EVENT_CODE is no longer used.
Set DATA_DIR to a mounted persistent storage directory; without persistent storage photos may be lost on restart. Use one service instance. Enable HTTPS. After deployment, create a QR code from the actual HTTPS URL and test on iPhone and Android using separate devices. Do not publish staff photos without appropriate consent and company approval. Delete the photos after the agreed retention period. This is a small-event starter application, not a production security-audited service. No live URL or QR code is included. Browser camera support and HEIC compatibility vary; JPEG is recommended. Upload up to 10 files and 30 MB per batch.
