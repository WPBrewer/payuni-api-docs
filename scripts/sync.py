#!/usr/bin/env python3
"""Regenerate PAYUNi ShowDoc pages as Markdown in the repo root.

Uses only the Python standard library. Re-runnable and deterministic:
unchanged pages keep their existing capture date so a second run is a no-op.
Pages that disappeared from the official catalog are listed and left on disk.
Also rewrites the README.md table of contents between TOC markers.
"""

from __future__ import annotations

import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

ITEM_ID = 7
BASE = "https://docs.payuni.com.tw/server/index.php"
SITE = "https://docs.payuni.com.tw/web/#"
UA = "Mozilla/5.0 (compatible; payuni-api-docs-sync/1.0)"
ROOT = Path(__file__).resolve().parent.parent
DATE_RE = re.compile(r"擷取日期：(\d{4}-\d{2}-\d{2})")
FILE_RE = re.compile(r"^payuni-(\d+)-.+\.md$")
TOC_RE = re.compile(r"\A\s*\[TOC\][ \t]*\n*")
TOC_START = "<!-- TOC:START -->"
TOC_END = "<!-- TOC:END -->"
CHANGELOG_PAGE_ID = 25
README_PATH = ROOT / "README.md"

# Stable English short names. Existing repo files keep their original names.
SLUGS = {
    24: "overview",
    25: "changelog",
    29: "encrypt-php",
    30: "error-trade-query",
    34: "upp",
    36: "atm",
    37: "cvs",
    38: "trade-close",
    39: "trade-cancel",
    40: "credit-bind-query",
    41: "credit-bind-cancel",
    42: "error-trade-cancel",
    43: "error-trade-close",
    44: "error-upp",
    45: "error-credit",
    46: "error-atm",
    47: "error-cvs",
    48: "error-credit-bind-query",
    49: "error-credit-bind-cancel",
    50: "bank-codes",
    51: "cvs-codes",
    53: "onepage-notify",
    56: "encrypt-array",
    67: "sdk",
    70: "error-icash",
    71: "error-icash-refund",
    72: "icash-refund",
    73: "atm-notify",
    74: "cvs-notify",
    75: "order-expire-notify",
    76: "offline-refund",
    77: "offline-cancel-refund",
    78: "error-offline-refund",
    79: "cart-module",
    80: "upp-notify",
    81: "error-aftee",
    82: "error-aftee-confirm",
    83: "error-aftee-refund",
    84: "aftee-refund",
    85: "aftee-confirm",
    103: "logistics-ship-map",
    119: "error-logistics",
    120: "logistics-status-codes",
    123: "logistics-print-label",
    124: "logistics-query",
    153: "credit-trade-status",
    156: "error-common",
    164: "trade-query",
    170: "trade-amount-limit",
    172: "trade-finite-query",
    219: "grant-query",
    220: "error-grant-withdraw",
    231: "withdraw-query",
    245: "docs-application",
    246: "docs-manual",
    269: "home-delivery-get-obt-number-pdf",
    270: "home-delivery-download-pdf",
    274: "logistics-home-notify",
    291: "logistics-cvs-notify",
    292: "docs-logistics-safety",
    300: "linepay-refund",
    305: "period-page",
    306: "period-notify",
    307: "error-period",
    310: "error-period-status",
    311: "period-mdf-status",
    312: "encrypt-nodejs",
    315: "error-open-point",
    316: "period-modify",
    317: "error-period-modify",
    318: "error-period-query",
    320: "period-query",
    325: "error-linepay",
    326: "linepay",
    328: "error-period-exchange",
    329: "period",
    330: "period-exchange",
    331: "period-exchange-page",
    333: "cancel-cvs",
    334: "error-cancel-cvs",
    343: "encrypt-java",
    344: "invoice-notify",
    347: "error-linepay-refund",
    350: "aftee-direct",
    374: "test-data",
    377: "jkopay-refund",
    378: "error-jkopay-refund",
    381: "offline-payment-refund",
    386: "jkopay",
    387: "error-jkopay",
    390: "coupon-notify",
    391: "coupon-chk-use",
    392: "coupon-pay",
    393: "error-coupon-chk-use",
    394: "error-coupon-pay",
    511: "iframe-version-diff",
    512: "iframe",
    513: "iframe-v2",
    514: "iframe-notify",
    515: "error-iframe",
    520: "linepay-notify",
    521: "jkopay-notify",
    522: "credit",
    534: "gogopay-close",
    535: "error-gogopay",
}


def post(api: str, fields: dict, retries: int = 4) -> dict:
    url = f"{BASE}?s={api}"
    body = urllib.parse.urlencode(fields).encode()
    last_err = None
    for attempt in range(retries):
        req = urllib.request.Request(
            url,
            data=body,
            method="POST",
            headers={
                "Content-Type": "application/x-www-form-urlencoded",
                "User-Agent": UA,
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                raw = resp.read().decode("utf-8")
            data = json.loads(raw)
            if not isinstance(data, dict):
                raise RuntimeError(f"unexpected JSON type: {type(data).__name__}")
            return data
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, RuntimeError) as exc:
            last_err = exc
            if attempt + 1 < retries:
                time.sleep(2 ** attempt)
    raise RuntimeError(f"{api} {fields} failed: {last_err}")


def walk_menu(node, path, out):
    if isinstance(node, list):
        for item in node:
            walk_menu(item, path, out)
        return
    if not isinstance(node, dict):
        return
    if "page_id" in node and "page_title" in node and "pages" not in node and "catalogs" not in node:
        out.append(
            {
                "page_id": int(node["page_id"]),
                "page_title": node.get("page_title") or "",
                "cat_id": node.get("cat_id"),
                "path": list(path),
            }
        )
    for page in node.get("pages") or []:
        walk_menu(page, path, out)
    for cat in node.get("catalogs") or []:
        name = cat.get("cat_name") or ""
        walk_menu(cat, path + [name], out)


def fetch_menu():
    payload = post("/api/item/info", {"item_id": ITEM_ID})
    if payload.get("error_code") != 0:
        raise RuntimeError(
            f"item/info error_code={payload.get('error_code')} "
            f"error_message={payload.get('error_message')}"
        )
    data = payload.get("data") or {}
    menu = data.get("menu") or {}
    if not isinstance(menu, dict):
        raise RuntimeError("item/info returned no menu")
    return menu


def flatten_catalog(menu):
    pages = []
    walk_menu(menu, [], pages)
    # de-dupe while preserving catalog order
    seen = set()
    ordered = []
    for page in pages:
        if page["page_id"] in seen:
            continue
        seen.add(page["page_id"])
        ordered.append(page)
    if not ordered:
        raise RuntimeError("catalog returned no pages")
    return ordered


def fetch_catalog():
    return flatten_catalog(fetch_menu())


def fetch_page(page_id: int) -> dict:
    payload = post("/api/page/info", {"page_id": page_id})
    if payload.get("error_code") != 0 or not payload.get("data"):
        raise RuntimeError(
            f"error_code={payload.get('error_code')} "
            f"error_message={payload.get('error_message')}"
        )
    return payload["data"]


def existing_files():
    found = {}
    for path in sorted(ROOT.glob("payuni-*.md")):
        match = FILE_RE.match(path.name)
        if match:
            found[int(match.group(1))] = path
    return found


def slug_for(page_id: int, page: dict, catalog_page: dict) -> str:
    if page_id in SLUGS:
        return SLUGS[page_id]
    content = page.get("page_content") or ""
    endpoints = re.findall(
        r"https?://(?:sandbox-)?api\.payuni\.com\.tw(/api/[A-Za-z0-9_./-]+)",
        content,
    )
    for endpoint in endpoints:
        if "/attachment/" in endpoint:
            continue
        slug = endpoint[len("/api/") :].strip("/").replace("_", "-").replace("/", "-")
        slug = re.sub(r"[^a-z0-9-]+", "-", slug.lower()).strip("-")
        if slug:
            return slug
    title = catalog_page.get("page_title") or page.get("page_title") or f"page-{page_id}"
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return slug or f"page-{page_id}"


def normalize_content(content: str) -> str:
    if content is None:
        content = ""
    content = content.replace("\r\n", "\n").replace("\r", "\n")
    # Existing files keep API entities such as &#039; and drop the ShowDoc [TOC] marker.
    content = TOC_RE.sub("", content, count=1)
    if not content.endswith("\n"):
        content += "\n"
    return content


def render(page_id: int, page: dict, capture_date: str) -> str:
    item_id = page.get("item_id") or ITEM_ID
    title = page.get("page_title") or ""
    body = normalize_content(page.get("page_content") or "")
    header = (
        "<!-- 本檔由 ShowDoc API 擷取，請勿手動編輯；更新方式見 Linear WPB-324 -->\n"
        f"> 來源：{SITE}/{item_id}/{page_id}\n"
        f"> 版本：{title} ｜ 擷取日期：{capture_date}\n"
        "\n"
    )
    return header + body


def split_existing(text: str):
    date_match = DATE_RE.search(text)
    old_date = date_match.group(1) if date_match else None
    return old_date, text


def same_except_date(old_text: str, new_text_today: str, old_date: str | None) -> bool:
    if not old_date:
        return False
    rebuilt = DATE_RE.sub(f"擷取日期：{old_date}", new_text_today, count=1)
    return old_text == rebuilt


def md_link_text(text: str) -> str:
    return (text or "").replace("\\", "\\\\").replace("[", "\\[").replace("]", "\\]")


def page_filename(page_id: int, local: dict) -> str | None:
    path = local.get(page_id)
    if path is not None and path.exists():
        return path.name
    slug = SLUGS.get(page_id)
    if slug:
        candidate = ROOT / f"payuni-{page_id}-{slug}.md"
        if candidate.exists():
            return candidate.name
    matches = sorted(ROOT.glob(f"payuni-{page_id}-*.md"))
    return matches[0].name if matches else None


def find_catalog_page(menu, page_id: int):
    found = []
    walk_menu(menu, [], found)
    for page in found:
        if page["page_id"] == page_id:
            return page
    return None


def render_menu_toc(node, local: dict, indent: int, skip_ids: set[int]) -> list[str]:
    lines = []
    pad = "  " * indent
    if not isinstance(node, dict):
        return lines
    for page in node.get("pages") or []:
        page_id = int(page["page_id"])
        if page_id in skip_ids:
            continue
        filename = page_filename(page_id, local)
        if not filename:
            continue
        title = page.get("page_title") or filename
        lines.append(f"{pad}- [{md_link_text(title)}]({filename})")
    for cat in node.get("catalogs") or []:
        name = cat.get("cat_name") or "未命名分類"
        child = render_menu_toc(cat, local, indent + 1, skip_ids)
        if not child:
            continue
        lines.append(f"{pad}- **{name}**")
        lines.extend(child)
    return lines


def render_toc(menu: dict, local: dict) -> str:
    lines = ["## 目錄", ""]
    changelog = find_catalog_page(menu, CHANGELOG_PAGE_ID)
    changelog_file = page_filename(CHANGELOG_PAGE_ID, local)
    if changelog and changelog_file:
        title = changelog.get("page_title") or "修改記錄"
        lines.append(f"**修改記錄：** [{md_link_text(title)}]({changelog_file})")
        lines.append("")
    skip_ids = {CHANGELOG_PAGE_ID} if changelog_file else set()
    lines.extend(render_menu_toc(menu, local, 0, skip_ids))
    return "\n".join(lines).rstrip() + "\n"


def update_readme_toc(menu: dict, local: dict) -> bool:
    toc_body = render_toc(menu, local)
    block = f"{TOC_START}\n{toc_body}{TOC_END}"
    if README_PATH.exists():
        text = README_PATH.read_text(encoding="utf-8")
    else:
        text = "# payuni-api-docs\n"
    if TOC_START in text and TOC_END in text:
        pattern = re.compile(
            re.escape(TOC_START) + r".*?" + re.escape(TOC_END),
            re.DOTALL,
        )
        new_text = pattern.sub(lambda _: block, text, count=1)
    else:
        suffix = "" if text.endswith("\n") else "\n"
        new_text = text + suffix + "\n" + block + "\n"
    if new_text == text:
        return False
    README_PATH.write_text(new_text, encoding="utf-8")
    return True


def main() -> int:
    today = date.today().isoformat()
    menu = fetch_menu()
    catalog = flatten_catalog(menu)
    local = existing_files()
    catalog_ids = {p["page_id"] for p in catalog}

    updated = []
    added = []
    unchanged = []
    failed = []
    gone = []

    for page_id, path in sorted(local.items()):
        if page_id not in catalog_ids:
            gone.append((page_id, path.name))

    for catalog_page in catalog:
        page_id = catalog_page["page_id"]
        try:
            page = fetch_page(page_id)
        except Exception as exc:
            failed.append((page_id, str(exc)))
            print(f"FAIL {page_id}: {exc}", file=sys.stderr)
            continue

        existing = local.get(page_id)
        slug = slug_for(page_id, page, catalog_page)
        path = existing if existing is not None else ROOT / f"payuni-{page_id}-{slug}.md"

        old_text = path.read_text(encoding="utf-8") if path.exists() else None
        old_date = None
        if old_text is not None:
            old_date, _ = split_existing(old_text)

        candidate_today = render(page_id, page, today)
        if old_text is not None and same_except_date(old_text, candidate_today, old_date):
            unchanged.append((page_id, path.name))
            continue

        capture_date = today
        new_text = candidate_today
        if old_text is None:
            path.write_text(new_text, encoding="utf-8")
            added.append((page_id, path.name, page.get("page_title") or catalog_page["page_title"]))
            print(f"ADD  {path.name}")
        elif old_text != new_text:
            path.write_text(new_text, encoding="utf-8")
            updated.append((page_id, path.name, page.get("page_title") or catalog_page["page_title"]))
            print(f"UPD  {path.name}")
        else:
            unchanged.append((page_id, path.name))

        time.sleep(0.03)

    print()
    print(f"catalog_pages={len(catalog)}")
    print(f"updated={len(updated)}")
    for page_id, name, title in updated:
        print(f"  updated {page_id} {name} ({title})")
    print(f"added={len(added)}")
    for page_id, name, title in added:
        print(f"  added {page_id} {name} ({title})")
    print(f"unchanged={len(unchanged)}")
    for page_id, name in unchanged:
        print(f"  unchanged {page_id} {name}")
    print(f"gone_from_site={len(gone)}")
    for page_id, name in gone:
        print(f"  gone {page_id} {name}")
    print(f"failed={len(failed)}")
    for page_id, err in failed:
        print(f"  failed {page_id} {err}")

    local = existing_files()
    toc_changed = update_readme_toc(menu, local)
    print(f"readme_toc={'updated' if toc_changed else 'unchanged'}")

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
