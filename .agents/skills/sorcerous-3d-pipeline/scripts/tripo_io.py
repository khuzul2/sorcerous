#!/usr/bin/env python3
"""Safe file inspection, signed HTTPS PUT upload, and asset download helper for Tripo3D MCP.

Security design:
- Never prints or logs signed URLs, upload headers, or object_key values.
- Automatically deletes temporary grant/URL files in a finally block after execution.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import mimetypes
import sys
import urllib.error
import urllib.request
from pathlib import Path

ALLOWED_MIMES = {"image/png", "image/jpeg", "image/webp"}
MAX_UPLOAD_BYTES = 20 * 1024 * 1024  # 20 MiB Tripo grant limit


def detect_mime(path: Path) -> str:
    ext = path.suffix.lower()
    if ext == ".png":
        return "image/png"
    if ext in {".jpg", ".jpeg"}:
        return "image/jpeg"
    if ext == ".webp":
        return "image/webp"
    guessed, _ = mimetypes.guess_type(str(path))
    return guessed or "application/octet-stream"


def cmd_inspect_image(args: argparse.Namespace) -> int:
    img_path = Path(args.image).resolve()
    if not img_path.is_file():
        print(json.dumps({"ok": False, "error": f"File not found: {img_path}"}))
        return 1

    data = img_path.read_bytes()
    size_bytes = len(data)
    content_type = detect_mime(img_path)
    if content_type not in ALLOWED_MIMES:
        print(json.dumps({"ok": False, "error": f"Unsupported MIME type: {content_type}"}))
        return 1
    if size_bytes < 1 or size_bytes > MAX_UPLOAD_BYTES:
        print(json.dumps({"ok": False, "error": f"Image size {size_bytes} outside 1..{MAX_UPLOAD_BYTES} bytes"}))
        return 1

    digest_prefix = hashlib.sha256(data).hexdigest()[:12]
    print(
        json.dumps(
            {
                "ok": True,
                "file": img_path.name,
                "content_type": content_type,
                "size_bytes": size_bytes,
                "sha256_prefix": digest_prefix,
            }
        )
    )
    return 0


def cmd_put_upload(args: argparse.Namespace) -> int:
    img_path = Path(args.file).resolve()
    grant_path = Path(args.grant_file).resolve()
    if not img_path.is_file():
        print(json.dumps({"ok": False, "error": f"Image file not found: {img_path}"}))
        return 1
    if not grant_path.is_file():
        print(json.dumps({"ok": False, "error": "Grant file not found"}))
        return 1

    try:
        grant = json.loads(grant_path.read_text(encoding="utf-8"))
        upload_url = grant.get("upload_url")
        required_headers = dict(grant.get("required_headers") or {})
        if not upload_url or not isinstance(upload_url, str):
            print(json.dumps({"ok": False, "error": "Grant JSON missing upload_url"}))
            return 1

        payload = img_path.read_bytes()
        headers = {str(k): str(v) for k, v in required_headers.items()}
        if not any(k.lower() == "content-type" for k in headers):
            headers["Content-Type"] = detect_mime(img_path)
        headers["Content-Length"] = str(len(payload))

        req = urllib.request.Request(upload_url, data=payload, headers=headers, method="PUT")
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                status = resp.status
        except urllib.error.HTTPError as exc:
            print(json.dumps({"ok": False, "status": exc.code, "reason": exc.reason}))
            return 1

        print(json.dumps({"ok": 200 <= status < 300, "status": status, "uploaded_bytes": len(payload)}))
        return 0 if 200 <= status < 300 else 1
    finally:
        if not args.keep_grant and grant_path.exists():
            try:
                grant_path.unlink()
            except OSError:
                pass


def cmd_download(args: argparse.Namespace) -> int:
    url_file = Path(args.url_file).resolve()
    out_path = Path(args.out).resolve()
    if not url_file.is_file():
        print(json.dumps({"ok": False, "error": "URL file not found"}))
        return 1

    try:
        raw = url_file.read_text(encoding="utf-8").strip()
        if raw.startswith("{"):
            parsed = json.loads(raw)
            url = parsed.get("url") or parsed.get("model_url") or parsed.get("download_url")
        else:
            url = raw

        if not url or not isinstance(url, str):
            print(json.dumps({"ok": False, "error": "No url/model_url/download_url in URL file"}))
            return 1

        out_path.parent.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(url, method="GET")
        try:
            with urllib.request.urlopen(req, timeout=180) as resp:
                body = resp.read()
                status = resp.status
        except urllib.error.HTTPError as exc:
            print(json.dumps({"ok": False, "status": exc.code, "reason": exc.reason}))
            return 1

        out_path.write_bytes(body)
        print(
            json.dumps(
                {
                    "ok": True,
                    "status": status,
                    "saved_to": str(out_path),
                    "bytes": len(body),
                    "ext": out_path.suffix.lower(),
                }
            )
        )
        return 0
    finally:
        if not args.keep_url_file and url_file.exists():
            try:
                url_file.unlink()
            except OSError:
                pass


def main() -> int:
    parser = argparse.ArgumentParser(description="Tripo3D safe upload/download I/O utility.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_inspect = sub.add_parser("inspect-image", help="Inspect image MIME type and exact byte length.")
    p_inspect.add_argument("image", help="Path to PNG/JPEG/WebP image.")
    p_inspect.set_defaults(func=cmd_inspect_image)

    p_put = sub.add_parser("put-upload", help="Upload image bytes using a temporary grant JSON file.")
    p_put.add_argument("--file", required=True, help="Path to local image file.")
    p_put.add_argument("--grant-file", required=True, help="Path to temporary JSON with upload_url & required_headers.")
    p_put.add_argument("--keep-grant", action="store_true", help="Do not delete grant file after upload.")
    p_put.set_defaults(func=cmd_put_upload)

    p_dl = sub.add_parser("download", help="Download a signed model/export URL from a temp file.")
    p_dl.add_argument("--url-file", required=True, help="Path to temp file containing raw URL or JSON with url/model_url/download_url.")
    p_dl.add_argument("--out", required=True, help="Destination file path.")
    p_dl.add_argument("--keep-url-file", action="store_true", help="Do not delete URL file after download.")
    p_dl.set_defaults(func=cmd_download)

    ns = parser.parse_args()
    return ns.func(ns)


if __name__ == "__main__":
    sys.exit(main())
