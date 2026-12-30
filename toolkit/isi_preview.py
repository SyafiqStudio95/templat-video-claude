#!/usr/bin/env python3
"""Isi halaman preview daripada edit.json dan EDIT.md: python3 toolkit/isi_preview.py <projek>"""
import glob, html, json, os, re, subprocess, sys
P = os.path.abspath(sys.argv[1]); H = os.path.dirname(os.path.abspath(__file__))
E = json.load(open(os.path.join(P, "edit.json"), encoding="utf8"))
idx = open(os.path.join(P, "index.html"), encoding="utf8").read()
total = float(re.search(r'data-composition-id="main"[^>]*data-duration="([\d.]+)"', idx)[1])
asal = sum(float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
           capture_output=True, text=True, check=True).stdout) for f in glob.glob(os.path.join(P, "assets/video/c[0-9]*.mp4")))
bab = [[0.0, "Hook", " ".join(l["text"] for l in E["hook"]["lines"])]]
for c in E["cards"]:
    st = float(re.search(rf'<div id="{re.escape(c["id"])}"[^>]*data-start="([\d.]+)"', idx)[1])
    nama = c.get("title") or c.get("name") or c.get("head") or c.get("stat") or c.get("tag") or c["id"]
    bab.append([st, nama, c.get("sub") or c.get("label") or c.get("button") or ""])
bab.sort(key=lambda b: b[0])
tajuk = next((c["title"] for c in E["cards"] if c["kind"] == "title"), os.path.basename(P))
s = open(os.path.join(H, "preview-page.html"), encoding="utf8").read()
for k, v in {"TAJUK": html.escape(tajuk), "SAAT": f"{total:.1f}", "ASAL": f"{asal:.0f}", "POTONGAN": str(len(E["edl"])),
             "BAB": json.dumps(bab, ensure_ascii=False).replace("</", "<\\/")}.items():
    s = s.replace("{{" + k + "}}", v)
open(os.path.join(P, "preview", "index.html"), "w", encoding="utf8").write(s)
print("halaman preview diisi:", len(bab), "bab")
