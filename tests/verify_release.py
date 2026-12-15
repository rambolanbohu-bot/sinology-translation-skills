#!/usr/bin/env python3
"""Offline structural and hygiene checks; NOT an assistant functional test."""
from pathlib import Path
import re, sys, xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]
names=["ste-master","ste-author-dna","ste-glossary","ste-quality-review"]
for name in names:
    p=root/name
    md=(p/"SKILL.md").read_text(encoding="utf-8")
    meta=(p/"agents/openai.yaml").read_text(encoding="utf-8")
    assert md.startswith(f"---\nname: {name}\ndescription: ")
    assert "\n---\n" in md[4:]
    assert len(md.splitlines())<500
    assert (p/"assets/icon.svg").is_file()
    ET.parse(p/"assets/icon.svg")
    assert f"display_name: STE " in meta and "assets/icon.svg" in meta
    assert len(re.findall(r"(?m)^\d+\. ",md))>=4
    assert "## Safeguards" in md
    assert not re.search(r"CP\d{2,5}|B00[1-9]|rambolanbohu|3\.1GB|credential material from internal",md,re.I)
q=(root/"ste-quality-review/SKILL.md").read_text(encoding="utf-8")
assert (root/"ste-quality-review/references/quality-dimensions.md").exists()
assert q.count("quality-dimensions.md")>=1
for fn in ["README.md","README.zh-CN.md","INSTALL.md","TESTING.md","CONTRIBUTING.md","SECURITY.md","CHANGELOG.md"]:
    assert (root/fn).is_file()
for p in root.rglob("*"):
    if p.is_file() and p.suffix.lower() in {".md",".yaml",".svg",".py"}:
        s=p.read_text(encoding="utf-8")
        for pat in [r"ghp_[A-Za-z0-9]{20,}",r"github_pat_[A-Za-z0-9_]{20,}",r"sk-[A-Za-z0-9_-]{25,}",r"BEGIN (?:RSA |OPENSSH )?PRIVATE KEY",r"rambo"+r"lanbohu-bot",r"CP(?:1|2|3)\d{2}",r"@gmail\.com",r"[A-Fa-f0-9]{64}"]:
            assert not re.search(pat,s), f"unsafe pattern {pat} in {p}"
print("PASS: 4 skills, required files, references, SVGs and heuristic sensitive-content checks")
