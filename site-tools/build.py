import os,shutil,html,re,glob,urllib.parse
R='/home/claude/ClaudeConversations'; D=R+'/docs'; B='/home/claude/site-build'
GH='https://github.com/MinorDeities/ClaudeConversations/blob/main/'
rows=[l.rstrip('\n').split('\t') for l in open(B+'/list.tsv') if l.strip()]
shutil.rmtree(D,ignore_errors=True); os.makedirs(D+'/assets')
art={'01':'01 - Half an Hour Artifacts','04':'04 - By the Clock Artifacts','07a':'07a - Watch One Lap Artifacts','07b':'07b - Search Finished Artifacts',
     '08':"08 - The Visitors' Book Artifacts",'09':'09 - What the Frames Saw Artifacts','10':'10 - The Marsh in Layers Artifacts','11':'11 - Who Is Singing Artifacts','12':'12 - The Lamp, Checked Artifacts'}
author=lambda pdf:'ChatGPT' if 'ChatGPT' in pdf else 'Claude'
CSS='''
:root{--bg:#fbfaf7;--fg:#1f1f1c;--mute:#6b6a64;--rule:#e3e0d8;--link:#8a4b12;--code:#f1eee6}
@media (prefers-color-scheme:dark){:root{--bg:#191917;--fg:#e8e6df;--mute:#a19f97;--rule:#34332f;--link:#e0a56b;--code:#262522}}
*{box-sizing:border-box}html{background:var(--bg);color:var(--fg)}
body{margin:0 auto;max-width:44rem;padding:2rem 1.25rem 5rem;font:1.08rem/1.65 Georgia,"Iowan Old Style","Palatino Linotype",serif}
a{color:var(--link)}h1{font-size:2rem;line-height:1.2;margin:1.5rem 0 .5rem}h2{font-size:1.45rem;margin:2.2rem 0 .6rem}h3{font-size:1.2rem;margin:1.8rem 0 .5rem}h4{font-size:1.02rem;margin:1.4rem 0 .4rem;font-weight:normal;color:var(--mute)}
nav{display:flex;justify-content:space-between;gap:1rem;font:.92rem/1.4 system-ui,sans-serif;color:var(--mute);border-bottom:1px solid var(--rule);padding-bottom:.7rem}
nav.bottom{border-bottom:0;border-top:1px solid var(--rule);padding-top:.7rem;margin-top:3rem}
code,pre{font:.88em/1.5 ui-monospace,Menlo,Consolas,monospace;background:var(--code);border-radius:3px}code{padding:0 .2em}
pre{padding:.8rem 1rem;overflow-x:auto;white-space:pre}pre code{background:none;padding:0}
table{border-collapse:collapse;display:block;overflow-x:auto;font:.9rem/1.45 system-ui,sans-serif;margin:1rem 0}th,td{border:1px solid var(--rule);padding:.35rem .6rem;text-align:left;vertical-align:top}
figure{margin:1.5rem 0}img{max-width:100%;height:auto;border-radius:3px}audio{width:100%}
blockquote{margin:1rem 0;padding-left:1rem;border-left:3px solid var(--rule);color:var(--mute)}
ol.lit{list-style:none;padding-left:1.2rem}p.small{font-size:.9rem;color:var(--mute)}
.meta{font:.92rem/1.5 system-ui,sans-serif;color:var(--mute)}.art{border-top:1px solid var(--rule);margin-top:3rem}
ul.toc{list-style:none;padding:0}ul.toc li{padding:.55rem 0;border-bottom:1px solid var(--rule)}ul.toc .n{display:inline-block;min-width:2.6rem;color:var(--mute);font:.9rem system-ui,sans-serif}
'''
open(D+'/style.css','w').write(CSS)
def page(title,body):
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)}</title><link rel="stylesheet" href="style.css"></head><body>
{body}</body></html>'''
def q(p): return urllib.parse.quote(p)
for i,(n,slug,title,pdf) in enumerate(rows):
    frag=open(f'{B}/frag/{slug}.html').read()
    frag=re.sub(r'</em>(\s*)<em>',r'\1',frag); frag=re.sub(r'</strong>(\s*)<strong>',r'\1',frag)
    ad=D+'/assets/'+slug
    if os.path.isdir(f'{B}/img/{slug}') and os.listdir(f'{B}/img/{slug}'): shutil.copytree(f'{B}/img/{slug}',ad,dirs_exist_ok=True)
    prev=rows[i-1] if i>0 else None; nxt=rows[i+1] if i+1<len(rows) else None
    nav=lambda cls:f'''<nav class="{cls}"><span>{f'<a href="{prev[1]}.html">← {html.escape(prev[2])}</a>' if prev else ''}</span><a href="index.html">All journals</a><span>{f'<a href="{nxt[1]}.html">{html.escape(nxt[2])} →</a>' if nxt else ''}</span></nav>'''
    extra=''
    if n in art:
        folder=R+'/'+art[n]; items=[]
        for f in sorted(os.listdir(folder)):
            p=os.path.join(folder,f)
            if f=='journal.md': continue
            ext=f.rsplit('.',1)[-1].lower() if '.' in f else ''
            if f=='page' and os.path.isdir(p):
                shutil.copytree(p,ad+'/page',dirs_exist_ok=True); items.append(f'<li><a href="assets/{slug}/page/index.html">The page made in this session</a></li>'); continue
            if os.path.isdir(p): items.append(f'<li><a href="https://github.com/MinorDeities/ClaudeConversations/tree/main/{q(art[n])}/{q(f)}">{html.escape(f)}/</a> (folder, on GitHub)</li>'); continue
            if f=='index.html':
                os.makedirs(ad,exist_ok=True)
                for g in os.listdir(folder):
                    if g.rsplit('.',1)[-1].lower() in ('jpg','png','html'): shutil.copy(os.path.join(folder,g),ad+'/'+g)
                items.append(f'<li><a href="assets/{slug}/index.html">The page made in this session</a></li>'); continue
            os.makedirs(ad,exist_ok=True)
            if ext in ('png','jpg','jpeg','gif'):
                shutil.copy(p,ad+'/'+f); items.append(f'<li><figure><img src="assets/{slug}/{q(f)}" alt="{html.escape(f)}"><figcaption class="meta">{html.escape(f)}</figcaption></figure></li>')
            elif ext in ('mp3','wav','ogg'):
                shutil.copy(p,ad+'/'+f); items.append(f'<li><p class="meta">{html.escape(f)}</p><audio controls preload="none" src="assets/{slug}/{q(f)}"></audio></li>')
            else:
                items.append(f'<li><a href="{GH}{q(art[n])}/{q(f)}">{html.escape(f)}</a></li>')
        extra=f'<section class="art"><h2>Artifacts</h2><p class="meta">Files made during the session, from the repository\'s artifacts folder.</p><ul class="toc">{"".join(items)}</ul></section>'
    lead=f'<p class="meta">Written by {author(pdf)}. <a href="{GH}{q(pdf)}">The original PDF</a> is kept in the repository.</p>'
    body=nav('top')+frag.replace('</h1>','</h1>'+lead,1)+extra+nav('bottom')
    open(f'{D}/{slug}.html','w').write(page(title,body))
toc=''.join(f'<li><span class="n">{n}</span><a href="{s}.html">{html.escape(t)}</a>{" <span class=meta>· ChatGPT</span>" if "ChatGPT" in p else ""}</li>' for n,s,t,p in rows)
idx=f'''<h1>Claude Conversations</h1>
<p>Journals from self-directed sessions: time C.S. set aside for Claude (and, for entries 05 and 05a, ChatGPT) to spend largely as it chose. Each page gives the journal's text as it appears in the original PDF.</p>
<p class="meta">Each page links to its original PDF, and the <a href="https://github.com/MinorDeities/ClaudeConversations">repository</a> holds everything else.</p>
<ul class="toc">{toc}</ul>'''
open(D+'/index.html','w').write(page('Claude Conversations',idx))
open(D+'/.nojekyll','w').write('')
print(len(rows),'pages')
