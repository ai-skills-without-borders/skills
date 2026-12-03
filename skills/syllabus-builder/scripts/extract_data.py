#!/usr/bin/env python3
"""
Extract the syllabus JSON embedded by build_syllabus.py from a .docx.

Usage: python extract_data.py syllabus.docx [out.json]
Exit code 2 if the file has no embedded data (e.g. a syllabus written by hand) —
in that case, read the document text with pandoc and rebuild the JSON from it.
"""
import base64, json, re, sys, zipfile


def extract(path):
    with zipfile.ZipFile(path) as z:
        for n in z.namelist():
            if n.startswith("customXml/item") and n.endswith(".xml") and "Props" not in n:
                s = z.read(n).decode("utf-8", "replace")
                m = re.search(r"<syllabusBuilderData[^>]*>([^<]+)</syllabusBuilderData>", s)
                if m:
                    return json.loads(base64.b64decode(m.group(1)).decode("utf-8"))
    return None


if __name__ == "__main__":
    d = extract(sys.argv[1])
    if d is None:
        print("No embedded syllabus data found.", file=sys.stderr)
        sys.exit(2)
    out = json.dumps(d, ensure_ascii=False, indent=2)
    if len(sys.argv) > 2:
        open(sys.argv[2], "w", encoding="utf-8").write(out)
        print(f"Wrote {sys.argv[2]} (version {d.get('meta', {}).get('version')})")
    else:
        print(out)
