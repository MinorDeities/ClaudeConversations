import subprocess,re,html,sys,difflib
def ref(pdf,title):
    t=subprocess.run(['pdftotext',pdf,'-'],capture_output=True,text=True).stdout
    keep=[]
    for ln in t.split('\n'):
        s=ln.strip()
        if re.fullmatch(r'Page \d+ of \d+',s) or re.fullmatch(r'\d{1,3}',s): continue
        if title and s==title: continue
        if title and re.fullmatch(re.escape(title)+r' \d+',s): continue
        keep.append(s)
    return ''.join(keep)
def mine(h):
    h=re.sub(r'<[^>]+>','',h); return html.unescape(h)
def norm(s): return re.sub(r'\s+','',s).replace('\u00ad','')
pdf,hf,title=sys.argv[1],sys.argv[2],sys.argv[3] if len(sys.argv)>3 else ''
a=norm(ref(pdf,title)); b=norm(mine(open(hf).read()))
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
bad=[(op,a[i1:i2][:80],b[j1:j2][:80]) for op,i1,i2,j1,j2 in sm.get_opcodes() if op!='equal']
print(f'{pdf}: ref {len(a)} chars, html {len(b)} chars, ratio {sm.ratio():.5f}, {len(bad)} diffs')
for x in bad[:12]: print('   ',x)
