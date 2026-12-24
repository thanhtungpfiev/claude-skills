r"""
Kiểm máy note đích trước khi xoá bản thô — mọi phép kiểm trong một lần chạy.

    python verify_note.py <note.md> [--raw <file-thô> ...] [--vault <gốc-vault>]

- LỖI (exit 1): ký tự vô hình U+00A0, bảng thiếu dòng ngăn cách, dòng trống cắt
  đôi một bảng.
- XEM LẠI (không đổi exit code): thứ giống rác sót (timestamp, "Reacted"...) — mốc
  phút trong dòng nguồn là hợp lệ, nên script chỉ ra chứ không kết luận thay.
- BẢN THÔ (không đổi exit code): dòng có U+00A0 trong file --raw, nơi lệnh khớp chuỗi
  sẽ trượt khi xoá.
- GHI VÀO BÁO CÁO: các `❓` còn treo; với --vault, wikilink trỏ note chưa tồn tại.

File --raw chỉ bị quét U+00A0. Script chỉ đọc, không sửa và không xoá gì; "không có
lỗi máy" KHÔNG có nghĩa là đủ ý so với nguồn.
"""
import argparse
import os
import re
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except AttributeError:
    pass

NBSP = chr(0xA0)
JUNK = re.compile(
    r"\b\d{1,2}:\d{2}\b|\bReacted\b|\b\d+ repl(?:y|ies)\b|Edit this page|Last modified by",
    re.IGNORECASE,
)
SEPARATOR = re.compile(r"^\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?$")
WIKILINK = re.compile(r"\[\[([^\]]+)\]\]")


def read_lines(path):
    with open(path, encoding="utf-8-sig") as f:
        return f.read().split("\n")


def unquote(line):
    """Bỏ dấu `>` của callout: bảng nằm trong callout vẫn là bảng."""
    return re.sub(r"^\s*(?:>\s?)*", "", line).strip()


def outside_fences(lines):
    """(số dòng 1-based, dòng); dòng trong code fence trả về None để giữ chỗ."""
    fence = None
    for no, line in enumerate(lines, 1):
        m = re.match(r"(`{3,}|~{3,})", unquote(line))
        if m and fence is None:
            fence = m.group(1)
            yield no, None
        elif fence is not None:
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence):
                fence = None
            yield no, None
        else:
            yield no, line


def table_errors(numbered):
    blocks, current = [], []
    for no, line in numbered:
        text = unquote(line) if line is not None else ""
        if text.startswith("|"):
            current.append((no, text))
        elif current:
            blocks.append((current, text == "" and line is not None))
            current = []
    if current:
        blocks.append((current, False))

    errors, prev_end = [], None
    for rows, blank_after in blocks:
        first = rows[0][0]
        if len(rows) < 2 or not SEPARATOR.match(rows[1][1]):
            if prev_end is not None and first == prev_end + 2:
                errors.append(f"dòng {first - 1}: dòng trống cắt đôi bảng")
            else:
                errors.append(f"dòng {first}: bảng thiếu dòng ngăn cách |---|")
        prev_end = rows[-1][0] if blank_after else None
    return errors


def vault_names(root):
    names = set()
    for _, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d != "node_modules"]
        for name in files:
            names.add(name.lower())
            if name.lower().endswith(".md"):
                names.add(name[:-3].lower())
    return names


def missing_links(numbered, names):
    missing = {}
    for no, line in numbered:
        if line is None:
            continue
        for m in WIKILINK.finditer(re.sub(r"`[^`]*`", "", line)):
            target = re.split(r"[|#]", m.group(1).replace("\\|", "|"))[0].strip()
            if target and target.split("/")[-1].lower() not in names:
                missing.setdefault(target, no)
    return [f"dòng {no}: [[{target}]]" for target, no in missing.items()]


def show(title, items):
    print(f"\n{title}: {len(items) or 'không có'}")
    for item in items:
        print(f"  {item}")


def main():
    ap = argparse.ArgumentParser(description="Kiểm máy note đích trước khi xoá bản thô")
    ap.add_argument("note")
    ap.add_argument("--raw", nargs="*", default=[], help="file thô sắp xoá")
    ap.add_argument("--vault", help="gốc vault, để tìm wikilink trỏ note chưa có")
    args = ap.parse_args()
    if args.vault and not os.path.isdir(args.vault):
        ap.error(f"không thấy thư mục vault: {args.vault}")

    try:
        lines = read_lines(args.note)
        raws = [(path, read_lines(path)) for path in args.raw]
    except (OSError, UnicodeDecodeError) as e:
        print(f"Không đọc được file: {e}", file=sys.stderr)
        return 2

    numbered = list(outside_fences(lines))
    errors = [f"dòng {i}: có U+00A0" for i, l in enumerate(lines, 1) if NBSP in l]
    raw_hits = []
    for path, raw in raws:
        hits = [str(i) for i, l in enumerate(raw, 1) if NBSP in l]
        if hits:
            shown = ", ".join(hits[:10]) + ("..." if len(hits) > 10 else "")
            raw_hits.append(f"{path}: U+00A0 ở {len(hits)} dòng ({shown})")
    errors += table_errors(numbered)

    show("LỖI", errors)
    show("XEM LẠI (có thể là rác sót)",
         [f"dòng {n}: {l.strip()[:100]}" for n, l in numbered if l and JUNK.search(l)])
    if raws:
        show("BẢN THÔ CÓ KÝ TỰ VÔ HÌNH", raw_hits)
    show("❓ CÒN TREO",
         [f"dòng {n}: {l.strip()[:100]}" for n, l in numbered if l and "❓" in l])
    if args.vault:
        show("WIKILINK TRỎ NOTE CHƯA CÓ", missing_links(numbered, vault_names(args.vault)))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
