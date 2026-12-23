#!/usr/bin/env python3
"""Validate universal wiki-link syntax and tag spelling.

Report-only by default; --strict exits 1 on violations.
Ignores code fences (examples live there).
"""
import os, re, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
wiki = re.compile(r"!?\[\[([^\]]+)\]\]")
tag = re.compile(r"(?<![\w/])#([A-Za-z][\w/-]*)")
namespaces = {"binder","kind","show","status","access","source","shelf","distro","host","knowledge"}
problems, links, tags = [], 0, 0
for dp, dn, fn in os.walk(root):
    dn[:] = [d for d in dn if d != ".git"]
    for f in fn:
        if not f.endswith(".md"): continue
        rel = os.path.relpath(os.path.join(dp, f), root)
        text = open(os.path.join(dp, f), encoding="utf-8", errors="replace").read()
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        for m in wiki.finditer(text):
            links += 1
            target = m.group(1).split("|")[0].strip()
            if target.endswith(".md") or target.startswith(("/", "http", "file:")):
                problems.append(f"{rel}: non-canonical wiki link [[{m.group(1)}]]")
        for m in tag.finditer(text):
            tags += 1
            t = m.group(1)
            if t != t.lower() or "_" in t:
                problems.append(f"{rel}: tag #{t} not lowercase kebab-case")
            elif "/" in t and t.split("/")[0] not in namespaces:
                problems.append(f"{rel}: tag #{t} namespace not in taxonomy")
print(f"wiki links: {links}, inline tags: {tags}, problems: {len(problems)}")
for p in problems[:40]: print(" ", p)
sys.exit(1 if problems and "--strict" in sys.argv else 0)
