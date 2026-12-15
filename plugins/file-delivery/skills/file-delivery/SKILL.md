---
name: file-delivery
description: "Send files through messaging platforms via MEDIA: tags — creation, safe paths, delivery."
version: 1.0.0
author: Nova (Hermes Agent)
tags: [media, delivery, file, discord, attachment, MEDIA, file-transfer]
---

# File Delivery Protocol

## Core Rule
**Never claim to send a file without actually creating it and attaching it with `MEDIA:`.**

Ghost-sending — describing file content without actually creating the file or including a MEDIA: tag — is indistinguishable from a broken bot to the user. The file must exist on disk, be in an allowed directory, and be referenced with `MEDIA:` in the response text.

## Gateway Permission Model

The gateway controls MEDIA delivery via `media_delivery_allow_dirs` in `~/.hermes/config.yaml`:

```yaml
media_delivery_allow_dirs:
  - /root/.hermes/cache/screenshots
```

**Default is EMPTY** — no directories are trusted. Files outside the listed directories are silently dropped with a warning in gateway logs (see diagnostic section below).

### How to configure

**Use the dotted key path `gateway.media_delivery_allow_dirs`** — the setting lives under the `gateway:` section in config.yaml. Using `media_delivery_allow_dirs` alone (without `gateway.`) creates a SECOND entry at root level, which is ignored.

```bash
# ✅ Correct — updates the gateway section
hermes config set gateway.media_delivery_allow_dirs '["/root/.hermes/cache/screenshots"]'

# ❌ Wrong — creates a separate root-level entry that does nothing
hermes config set media_delivery_allow_dirs '["/path"]'

# Always restart after changing
hermes gateway restart
```

**⚠️ Known format issue:** `hermes config set` stores the value as a YAML quoted string (`'["/path"]'`) rather than a native YAML list. If the gateway rejects the path despite correct config, check that the value is a proper list and not a string. Quick workaround: copy the file to `/root/.hermes/cache/screenshots/` (which works out of the box if you've configured it) instead of debugging the config format.

```bash
# Quick fallback — copy to screenshots cache
cp /path/to/file.pdf /root/.hermes/cache/screenshots/
# Then use MEDIA:/root/.hermes/cache/screenshots/file.pdf
```

### Recommended directories to include

| Directory | Content Type | Notes |
|-----------|-------------|-------|
| `/root/.hermes/cache/screenshots/` | Screenshots, PDFs, any deliverable | **Exists by default** — cleanest option |
| `/root/.hermes/document_cache/` | Documents | Create it first if needed |
| `/root/.hermes/image_cache/` | Images | Create it first if needed |
| `/root/.hermes/audio_cache/` | Audio | Create it first if needed |

Add multiple dirs:
```bash
hermes config set media_delivery_allow_dirs '["/root/.hermes/cache/screenshots","/root/.hermes/document_cache"]'
```

## The Pipeline

```
CREATE → VERIFY → DELIVER
```

Each step is mandatory. Skipping any step produces a ghost send.

### Step 1: CREATE

Write the file to an allowed delivery directory. The gateway checks `media_delivery_allow_dirs` in config.yaml — only files under these paths are delivered.

**Recommended (works out of the box after config):**
```bash
# Add the screenshots cache dir (already exists on most setups)
hermes config set media_delivery_allow_dirs '["/root/.hermes/cache/screenshots"]'
hermes gateway restart
```

| Directory | Content Type | Notes |
|-----------|-------------|-------|
| `/root/.hermes/cache/screenshots/` | Everything (docs, images, PDFs) | Already exists, cleanest option |
| `/root/.hermes/document_cache/` | Documents (PDF, DOCX, TXT) | Create if not exists |
| `/root/.hermes/image_cache/` | Images (PNG, JPG, WebP) | Create if not exists |
| `/root/.hermes/audio_cache/` | Audio (MP3, WAV, OGG) | Already created by TTS tool |

Files placed outside configured directories are rejected by the gateway's safety filter with a warning in gateway.log (even if they exist and are referenced with MEDIA:). The `success: true` from `send_message` refers to the message being sent — it does NOT mean the file was attached.

### Step 2: VERIFY

Before sending, confirm the file passes the gateway's checks:

```bash
# 1. File exists
ls -la /path/to/file

# 2. Parent directory is in media_delivery_allow_dirs
grep media_delivery_allow_dirs ~/.hermes/config.yaml

# 3. Extension is supported (pdf, png, jpg, docx, zip, mp3, wav, etc.)
# Unsupported extensions (.py, .json, .yaml) are silently dropped

# 4. File is non-empty (0-byte files are silently dropped)
```

**Note:** There is no pre-send verification script. The only reliable way to confirm delivery is to check gateway logs after sending (see Diagnosis section above).

### Step 3: DELIVER

Include `MEDIA:/absolute/path/to/file` in your response text. The gateway parses this tag and delivers the file as a native platform attachment (Discord file upload, Telegram document, etc.).

```text
Here's the file you requested:
MEDIA:/root/.hermes/document_cache/report.pdf
```

**For `send_message` tool calls:** The same MEDIA: syntax works — include it in the `message` parameter text.

**For direct Discord replies:** Include MEDIA: in your response text. The platform adapter extracts it before delivering the message.

## Supported File Extensions

The gateway's MEDIA: regex accepts:
- **Images:** png, jpg, jpeg, gif, webp
- **Video:** mp4, mov, avi, mkv, webm
- **Audio:** ogg, opus, mp3, wav, m4a, flac
- **Documents:** epub, pdf, zip, rar, 7z, docx, xlsx, pptx, txt, csv
- **Apps:** apk, ipa

Unsupported extensions (e.g., `.py`, `.json`, `.yaml`) are silently ignored by the gateway — the MEDIA: tag is dropped, the file never arrives. For such files, wrap them in a supported container (zip) or describe the content inline.

## Diagnosis When a File Doesn't Arrive

If `send_message` returns `success: true` but the recipient reports no file arrived, the gateway silently rejected the MEDIA path. Diagnosis:

1. **Check gateway logs for the rejection:**
   ```bash
   tail -50 ~/.hermes/logs/gateway.log | grep -i "media\|unsafe\|outside allowed"
   ```
   Look for: `WARNING gateway.platforms.base: Skipping unsafe MEDIA directive path outside allowed roots`

2. **Confirm the file is in an allowed directory:**
   ```bash
   grep media_delivery_allow_dirs ~/.hermes/config.yaml
   ```
   The file's parent dir must match an entry. Paths under `/root/` bare (like `/root/myfile.pdf`) are NOT allowed unless explicitly listed.

3. **Restart gateway after config changes:**
   The config is read at startup. `hermes config set` writes the value but `hermes gateway restart` is needed to pick it up.
   
   **Note:** `hermes gateway restart` often **times out** (exit code 124). This is expected — the CLI waits for the old process to drain. Always verify with:
   ```bash
   hermes gateway status
   # Look for: "Active: active (running)" with a recent timestamp
   ```
   If the old PID is still running, kill it explicitly:
   ```bash
   hermes gateway stop
   sleep 3
   hermes gateway start
   ```

4. **If the file is in `cache/screenshots/` and it still fails:**
   Check the file extension is in the supported list (see below). Unsupported extensions (`.py`, `.json`, `.yaml`) are silently dropped.

## Anti-Ghost Protocol (Hard Rules)

When a user asks for a file or you volunteer to send one:

1. **Ask** "I'll create and send that. Proceed?" if you don't have the file yet
2. **Create** the file in a directory listed in `media_delivery_allow_dirs`
3. **Verify** manually: `ls -la /path/to/file && grep media_delivery_allow_dirs ~/.hermes/config.yaml`
4. **Send** with `MEDIA:/path` in the response
5. **Confirm** by checking gateway logs if recipient says it didn't arrive
6. **Never** say "I sent it" unless step 4 happened

### Discord-Specific Notes
- **25MB file size limit** — Discord rejects files >25MB with error 413 "Request entity too large". Check file size before sending:
  ```bash
  ls -lh /path/to/file  # Check if >25MB
  ```
- **Fallback for files >25MB:** Upload to Google Drive (or other cloud) and share the link instead:
  ```python
  from google_helpers import drive_client
  from googleapiclient.http import MediaFileUpload
  svc = drive_client()
  media = MediaFileUpload('/path/to/file', mimetype='application/pdf', resumable=True)
  file = svc.files().create(body={'name': 'filename.pdf'}, media_body=media, fields='id').execute()
  perm = {'type': 'anyone', 'role': 'reader'}
  svc.permissions().create(fileId=file['id'], body=perm).execute()
  link = f"https://drive.google.com/file/d/{file['id']}/view"
  ```
- **PDFs work fine** via DISCORD MEDIA: attachments — the cause of "file not arriving" is almost always one of: (a) parent dir not in `media_delivery_allow_dirs`, (b) gateway not restarted after config change, (c) file extension not supported, or (d) file >25MB. Check gateway logs before trying alternative methods.
- **Fallback if MEDIA still fails:** Convert PDF pages to PNG images using `pdftoppm` and send each as MEDIA:. Images always render natively on Discord.
- **Verify in DM vs channel:** When replying in DM, use `send_message(target="discord:username")`. "discord" alone (no user) goes to the Home channel.

### Prohibited Patterns
- ❌ Saying "Here's the file" without creating the file — ghost sending
- ❌ Describing file contents with checkmark lists as if the file is attached
- ❌ Writing "Here's the JLPT N3 Answer Key PDF" without a MEDIA: tag
- ❌ Placing files outside safe delivery roots (/tmp/, ~/Downloads/, bare /root/)
- ❌ Referencing MEDIA: paths that don't point to real files
- ❌ Using .py, .json, .yaml extensions with MEDIA: (not recognized — use .zip instead)

## Cross-References

- **Multi-user DM routing:** See `multi-user-routing` skill — prevents delivering files to the wrong user's DM
- **Unicode PDF generation:** See `references/fpdf2-unicode-pdf.md` — creating PDFs with Japanese and Bengali text using fpdf2
