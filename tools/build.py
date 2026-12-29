#!/usr/bin/env python3
"""Baut aus dem Claude-Artifact (tools/quelle/index.html) die Offline-App. Aufruf: python3 tools/build.py
Bricht ab, wenn eine Stelle im Artifact nicht mehr passt; dann muss die Ersetzung hier angepasst werden."""
import hashlib,json,pathlib,re
R=pathlib.Path(__file__).resolve().parent.parent
T=R/'tools'
s=(T/'quelle/index.html').read_text('utf8')
def rep(a,b):
    global s
    assert s.count(a)==1,f'{s.count(a)}x gefunden: {a[:70]}'
    s=s.replace(a,b)
def cut(p):
    global s
    s,n=re.subn(p,'',s); assert n,p
cut(r'<link rel="artifact-thumbnail"[^>]*>\n?'); cut(r'<meta name="claude:search"[^>]*>\n?')
FF=''.join(f"@font-face{{font-family:{f};font-weight:{w};font-display:swap;src:url(fonts/{f.lower()}-{x}-wght-normal.woff2) format('woff2');unicode-range:{u}}}" for f,w in(('Figtree','300 900'),('Gabarito','400 900')) for x,u in(('latin-ext','U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF'),('latin','U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD')))
s,n=re.subn(r'<link rel="stylesheet" href="https://fonts\.googleapis[^>]*>',lambda m:'<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="icon-192.png"><meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#14121f" media="(prefers-color-scheme: dark)"><style>'+FF+'</style>',s); assert n==1
rep('content="width=device-width,initial-scale=1"','content="width=device-width,initial-scale=1,viewport-fit=cover"')
rep('<claude-share></claude-share>','')
rep("note('Vorschau: Deine Karten werden nur in diesem Browser gespeichert.');",'')
# Dateien speichern ohne Claude: normaler Download
rep("use('downloads').then(a=>dl=a);","dl={save:async({filename,data})=>{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([data],{type:filename.endsWith('.json')?'application/json':'text/plain'}));a.download=filename;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),6e4);toast('Gespeichert in deinen Downloads.')}};")
# Die grossen eigenen Stimmen (180 MB) bleiben weg: Wörter ohne Aufnahme spricht das Handy
s,n=re.subn(r"const SPR=\{[^}]*\};",'const SPR={};',s); assert n==1
rep("$('#lg').src=icon(0);boot();desktop();","$('#lg').src=icon(0);boot();\n"+(T/'vorlage/offline.js').read_text('utf8'))
assert 'https://' not in s.replace('https://claude.ai',''),'externer Link im Code'
(R/'index.html').write_text(s,'utf8')
(R/'manifest.webmanifest').write_text(json.dumps({'name':'Wordly','short_name':'Wordly','lang':'de','id':'./','start_url':'./','scope':'./','display':'standalone','background_color':'#ffffff','theme_color':'#ffffff','icons':[{'src':f'icon-{k}.png','sizes':f'{k}x{k}','type':'image/png','purpose':'any'} for k in(192,512)]+[{'src':'icon-maske.png','sizes':'512x512','type':'image/png','purpose':'maskable'}]},ensure_ascii=False,indent=1),'utf8')
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()[:10]
(R/'dateien.json').write_text(json.dumps([[str(p.relative_to(R/'ton')),h(p)] for p in sorted((R/'ton').rglob('*')) if p.is_file()]),'utf8')
K=['index.html','manifest.webmanifest','icon-192.png','icon-512.png']+[f'fonts/{p.name}' for p in sorted((R/'fonts').iterdir())]
v=hashlib.sha256(''.join(h(R/k) for k in K).encode()).hexdigest()[:10]
(R/'sw.js').write_text((T/'vorlage/sw.js').read_text('utf8').replace('__VERSION__',v).replace('__KERN__',json.dumps(['./'+k for k in K])),'utf8')
print('Version',v)
