import sys,difflib,re
exec(open('/home/claude/site-build/verify.py').read().split("pdf,hf,title=")[0])
pdf,hf,title=sys.argv[1:4]
a=norm(ref(pdf,title)); b=norm(mine(open(hf).read()))
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
ops=[(op,a[i1:i2],b[j1:j2],i1,j1) for op,i1,i2,j1,j2 in sm.get_opcodes() if op!='equal']
# pair moved chunks: a delete matched by an insert of same text elsewhere
dels=[o[1] for o in ops if o[0]=='delete']; ins=[o[2] for o in ops if o[0]=='insert']
left=[]
for o in ops:
    op,x,y,i,j=o
    if op=='delete' and x in ('•','\u200b'): continue
    if op=='delete' and x.startswith('(cid'): continue
    if op=='insert' and y=='-': continue
    if op=='insert' and y==re.sub(r'\s','',title): continue
    if op=='delete' and x in ins: continue
    if op=='insert' and y in dels: continue
    left.append((op,x[:60],y[:60],a[max(0,i-25):i+len(x)+25]))
print(f'{pdf}: {len(ops)} raw diffs, {len(left)} unexplained')
for l in left: print('   ',l)
