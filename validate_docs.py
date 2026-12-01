#!/usr/bin/env python3
"""Check main Markdown pages, site-navigation destinations, and local link paths."""
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT=Path(__file__).resolve().parent
pages=sorted(ROOT.glob('*.md'))
errors=[]
permalinks={}
for p in pages:
    if p.name=='UPDATE-INSTRUCTIONS.md':
        continue
    txt=p.read_text(encoding='utf-8')
    meta=re.match(r'\A---\n(.*?)\n---\n',txt,re.S)
    if not meta:
        errors.append(f'{p.name}: missing frontmatter');continue
    fields=meta.group(1)
    if not re.search(r'^layout: default$',fields,re.M): errors.append(f'{p.name}: missing default layout')
    for key in ['title','track','permalink']:
        if not re.search(r'^'+key+r':\s*\S',fields,re.M): errors.append(f'{p.name}: missing {key}')
    m=re.search(r'^permalink:\s*(\S+)',fields,re.M)
    if m:
        link=m.group(1)
        if link in permalinks: errors.append(f'{p.name}: duplicate permalink {link}')
        permalinks[link]=p.name
    content=txt[meta.end():]
    outside=[]
    fence=None
    for line in content.splitlines():
        m=re.match(r'^\s{0,3}('+chr(96)+r'{3,}|~{3,})(.*)$',line)
        if m:
            mark=m.group(1)
            if fence is None: fence=mark
            elif mark[0]==fence[0] and len(mark)>=len(fence) and not m.group(2).strip(): fence=None
            continue
        if fence is None: outside.append(line)
    if fence: errors.append(f'{p.name}: unclosed fenced block')
    prose='\n'.join(outside)
    if len(re.findall(r'^# [^\n]+',prose,re.M))!=1: errors.append(f'{p.name}: expected one H1')
    for href in re.findall(r'\]\(([^\s)]+)\)',prose):
        if href.startswith(('#','<')): continue
        parsed=urlsplit(href)
        if parsed.scheme or parsed.netloc or not parsed.path: continue
        dest=(p.parent/unquote(parsed.path)).resolve()
        if not dest.exists(): errors.append(f'{p.name}: missing local link {href}')
nav=(ROOT/'_data/navigation.yml').read_text(encoding='utf-8')
nav_urls=re.findall(r'^\s+url:\s*(\S+)',nav,re.M)
for url in nav_urls:
    if url not in permalinks: errors.append(f'Navigation target not found: {url}')
for url,name in permalinks.items():
    if url not in nav_urls: errors.append(f'Page absent from navigation: {name}')
if len(set(nav_urls))!=len(nav_urls): errors.append('Duplicate navigation targets')
if errors:
    print('\n'.join(errors));raise SystemExit(1)
print(f'PASS: {len(permalinks)} pages, {len(nav_urls)} navigation destinations, local link paths and balanced fences.')
print('Not checked: anchors, external URLs, Jekyll build, Mermaid rendering, browser accessibility.')
