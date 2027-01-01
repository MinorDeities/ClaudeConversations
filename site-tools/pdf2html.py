import pdfplumber, html, re, sys, collections, json
def cls(w):
    f=w['fontname'].split('+')[-1]
    mono='Mono' in f or 'Courier' in f
    bold=any(k in f for k in ('Bold','Semibold'))
    ital=any(k in f for k in ('Italic','Oblique'))
    return mono,bold,ital
def convert(path, images_by_page=None):
    images_by_page=images_by_page or {}
    with pdfplumber.open(path) as pdf:
        sizes=collections.Counter()
        for p in pdf.pages:
            for ch in p.chars: sizes[round(ch['size'],1)]+=1
        body=sizes.most_common(1)[0][0]
        items=[]  # (page, top, kind, payload)
        for pi,p in enumerate(pdf.pages):
            H=p.height
            tables=[]
            try:
                for t in p.find_tables():
                    rows=t.extract()
                    if rows and len(rows)>=2 and max(len(r) for r in rows)>=2:
                        tables.append(t.bbox); items.append((pi,t.bbox[1],'table',rows))
            except Exception: pass
            for k,(top,src) in enumerate(images_by_page.get(pi,[])):
                items.append((pi,top,'img',src))
            ws=p.extract_words(extra_attrs=['fontname','size'],keep_blank_chars=False,use_text_flow=True)
            def intable(w):
                return any(b[0]-1<=w['x0'] and w['x1']<=b[2]+1 and b[1]-1<=w['top'] and w['bottom']<=b[3]+1 for b in tables)
            lines=[]
            for w in ws:
                if intable(w): continue
                if w['size']<body-1.4 and (w['top']<0.07*H or w['top']>0.9*H): continue
                if lines and abs(w['top']-lines[-1]['top'])<2.5 and w['x0']>=lines[-1]['x1']-2:
                    L=lines[-1]; L['words'].append(w); L['x1']=w['x1']; L['size']=max(L['size'],w['size'])
                else:
                    lines.append({'top':w['top'],'bottom':w['bottom'],'x0':w['x0'],'x1':w['x1'],'size':w['size'],'words':[w]})
            for L in lines: items.append((pi,L['top'],'line',L))
        items.sort(key=lambda x:(x[0],x[1]))
        bigs=sorted({round(L['size'],1) for _,_,k,L in items if k=='line' and L['size']>=body+1.2},reverse=True)
        lvl={s:min(i+1,4) for i,s in enumerate(bigs)}
        # margin = most common line x0
        xs=collections.Counter(round(L['x0']) for _,_,k,L in items if k=='line' and abs(L['size']-body)<0.3)
        margin=xs.most_common(1)[0][0]
        pit=collections.Counter()
        ll=[(pi,L) for pi,_,k,L in items if k=='line' and abs(L['size']-body)<0.3]
        for (a,A),(b,Bq) in zip(ll,ll[1:]):
            if a==b: pit[round(Bq['top']-A['top'],0)]+=1
        pl=sorted(v for v,c in pit.items() for _ in range(c) if v>body*0.9)
        base=pl[len(pl)//5] if pl else body*1.4
        out=[]; cur=None; prev=None; ptop=None
        def flush():
            nonlocal cur
            if cur:
                out.append(cur); cur=None
        def inline(words):
            res=[];last=None;buf='';px=None
            for w in words:
                st=cls(w)
                sp = '' if px is None else (' ' if w['x0']-px>0.9 else '')
                if st!=last and buf:
                    res.append((last,buf,sp)); buf=''; sp2=''
                    last=st; buf=w['text']; px=w['x1']; continue
                last=st; buf+=sp+w['text']; px=w['x1']
            if buf: res.append((last,buf,''))
            s='';nxt=''
            for i,((m,b,it),t,sp) in enumerate(res):
                e=html.escape(t)
                if m: e=f'<code>{e}</code>'
                if it: e=f'<em>{e}</em>'
                if b: e=f'<strong>{e}</strong>'
                s+=nxt+e; nxt=sp
            return s
        for pi,top,kind,pl in items:
            if kind=='table':
                flush()
                rows=pl; h='<table>'
                for ri,r in enumerate(rows):
                    tag='th' if ri==0 else 'td'
                    h+='<tr>'+''.join(f'<{tag}>{html.escape((c or "").replace(chr(10)," "))}</{tag}>' for c in r)+'</tr>'
                out.append({'t':'raw','h':h+'</table>'}); prev=None; continue
            if kind=='img':
                flush(); out.append({'t':'raw','h':f'<figure><img src="{pl}" alt=""></figure>'}); prev=None; continue
            L=pl; words=L['words']; text=' '.join(w['text'] for w in words)
            allmono=all(cls(w)[0] for w in words)
            size=round(L['size'],1)
            if size in lvl:
                if cur and cur['t']=='h' and cur['lvl']==lvl[size] and prev and pi==prev[0] and top-prev[1]<L['size']*1.6:
                    cur['parts'].append(inline(words)); prev=(pi,L['bottom'],L); ptop=top; continue
                flush(); cur={'t':'h','lvl':lvl[size],'parts':[inline(words)]}; prev=(pi,L['bottom'],L); ptop=top; continue
            gap = (top-prev[1]) if prev and prev[0]==pi else (999 if not prev else 0.0)
            newpage = prev and prev[0]!=pi
            bullet = re.match(r'^(•|●|▪|◦|–|-|\(cid:\d+\))\s',text) and L['x0']<=margin+30
            number = re.match(r'^\d+[.)]\s',text) and L['x0']<=margin+30
            if allmono:
                segs=[(w['x0'],w['text'],(w['x1']-w['x0'])/max(1,len(w['text']))) for w in words]
                if cur and cur['t']=='pre' and (gap<L['size']*1.2 or newpage):
                    cur['rows'].append(segs); prev=(pi,L['bottom'],L); ptop=top; continue
                flush(); cur={'t':'pre','rows':[segs]}; prev=(pi,L['bottom'],L); ptop=top; continue
            pitch = (top-ptop) if (prev and prev[0]==pi and ptop is not None) else 999
            para_gap = pitch > base*1.18 if abs(L['size']-body)<0.3 else gap > L['size']*0.55
            if newpage and cur and cur['t']=='p':
                lastc=re.sub(r'<[^>]+>','',cur['parts'][-1]).rstrip()[-1:]
                para_gap = lastc in '.!?:”"’)' 
            if bullet or number:
                flush()
                ws2=words[1:] if bullet and re.fullmatch(r'•|●|▪|◦|–|-|\(cid:\d+\)',words[0]['text']) else words
                cur={'t':'li','ol':bool(number),'x0':L['x0'],'parts':[inline(ws2)]}; prev=(pi,L['bottom'],L); ptop=top; continue
            if cur and cur['t']=='li' and not para_gap and L['x0']>cur['x0']+3 or (cur and cur['t']=='li' and newpage and L['x0']>cur['x0']+3):
                cur['parts'].append(inline(words)); prev=(pi,L['bottom'],L); ptop=top; continue
            if cur and cur['t']=='p' and not para_gap and cur.get('size')==size:
                cur['parts'].append(inline(words)); prev=(pi,L['bottom'],L); ptop=top; continue
            flush(); cur={'t':'p','size':size,'ind':L['x0']>margin+20,'parts':[inline(words)]}; prev=(pi,L['bottom'],L); ptop=top
        flush()
    # render
    h=[];inlist=None
    for b in out:
        t=b['t']
        if t!='li' and inlist: h.append(f'</{inlist.split()[0]}>'); inlist=None
        if t=='h':
            x=' '.join(b['parts']); mm=re.fullmatch(r'<strong>(.*)</strong>',x)
            if mm and '<strong>' not in mm.group(1): x=mm.group(1)
            h.append(f"<h{b['lvl']}>{x}</h{b['lvl']}>")
        elif t=='p':
            cl=' class="small"' if b['size']<body-0.6 else (' class="indent"' if b['ind'] else '')
            h.append(f"<p{cl}>{' '.join(b['parts'])}</p>")
        elif t=='pre':
            allseg=[g for r in b['rows'] for g in r]
            cws=sorted(g[2] for g in allseg if len(g[1])>=2) or sorted(g[2] for g in allseg)
            cw=cws[len(cws)//2]; x0=min(g[0] for g in allseg)
            lines=[]
            for r in b['rows']:
                ln=''
                for gx,gt,_ in r:
                    col=int(round((gx-x0)/cw))
                    if col>len(ln): ln+=' '*(col-len(ln))
                    elif ln and col<=len(ln)-1 and not ln.endswith(' '): ln+=' '
                    ln+=gt
                lines.append(ln)
            h.append('<pre>'+html.escape('\n'.join(lines))+'</pre>')
        elif t=='li':
            tag='ol class="lit"' if b['ol'] else 'ul'
            if inlist!=tag:
                if inlist: h.append(f'</{inlist.split()[0]}>')
                h.append(f'<{tag}>'); inlist=tag
            body_=' '.join(b['parts'])
            h.append(f'<li>{body_}</li>')
        elif t=='raw': h.append(b['h'])
    if inlist: h.append(f'</{inlist.split()[0]}>')
    return '\n'.join(h)
if __name__=='__main__':
    imgs=json.loads(sys.argv[3]) if len(sys.argv)>3 else {}
    imgs={int(k):v for k,v in imgs.items()}
    open(sys.argv[2],'w').write(convert(sys.argv[1],imgs))
