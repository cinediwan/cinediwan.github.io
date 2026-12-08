import json,os,re,html,urllib.parse,unicodedata
def absolutize(s):
    def rep(m):
        v=m.group(2)
        if v.startswith(('http://','https://','/','#','mailto:','tel:','javascript:','data:')): return m.group(0)
        return '%s="/%s"'%(m.group(1),v[2:] if v.startswith('./') else v)
    return re.sub(r'(href|src)="([^"]+)"',rep,s)
SITE='https://cinediwan.github.io'
# people index
ppl=[]
for f in ['index.json']+[f'index{i}.json' for i in range(2,44)]:
    ppl+=json.load(open(f)).get('people',[])
print('people',len(ppl))
# per-person credits
cred={}
for f in os.listdir('data'):
    for p in json.load(open('data/'+f)).get('people',[]):
        cred[p['id']]=p.get('credits',[]) or []
        if p.get('info'): pass
print('with credits',len(cred))
# photo files present
try:
    tree=json.load(open('tree.json'))
except Exception:
    import glob as _g
    tree={'tree':[{'path':p} for p in _g.glob('photos/w/*.webp')]}
photos={x['path'] for x in tree['tree'] if x['path'].startswith('photos/w/')}
# work key map (title|type|year) -> key
works=json.load(open('out/works.json'))
PMAP=json.load(open('pmap.json'))
SPM=json.load(open('photos.json'))
wkey={}
for t,ty,y,n,k in works: wkey[(t,ty,y)]=k
# header/footer markup from the live page
src=open('new/works.html',encoding='utf-8').read()
top=src[src.index('<header'):src.index('</header>')+len('</header>')]
top=top.replace('<a href="works.html" class="on">','<a href="works.html">').replace('<a href="people.html">','<a href="people.html" class="on">')
top=absolutize(top)
foot=src[src.rindex('<div',0,src.index('mailto')):]
foot=foot[foot.index('<div'):]
if 'شروط الاستخدام' in foot:
    foot=foot[:foot.index('</div>',foot.index('cinediwan@outlook.com'))+6]
foot=absolutize(foot)
CSS=('<link rel="icon" href="/1-favicon.ico">'
 '<link rel="stylesheet" href="/style.css">'
 '<link rel="stylesheet" href="/site.css?v=2">'
 '<link rel="stylesheet" href="/pv.css?v=13">'
 '<style>.pwrap{max-width:1000px;margin:0 auto;padding:18px 18px 40px}'
 '.ph1{font-family:Amiri,serif;font-size:34px;margin:6px 0 2px;color:#0E1520;line-height:1.3}'
 '.pen{color:#5A6474;font-size:14px;direction:ltr;text-align:right;margin:0 0 6px}'
 '.pmeta{color:#6E0B26;font-size:14px;margin:0 0 14px}'
 '.pimg{width:180px;max-width:45%;border:1px solid #C9D2DE;border-radius:2px;display:block;margin:0 0 16px}'
 '.psec h2{font-family:Amiri,serif;font-size:22px;margin:22px 0 8px;border-inline-start:4px solid #6E0B26;padding-inline-start:10px}'
 'table.wtbl{width:100%;max-width:820px;border-collapse:collapse;font-size:15px}'
 'table.wtbl th{text-align:right;font-weight:600;font-size:12.5px;color:#5A6474;border-bottom:1px solid #C9D2DE;padding:6px 10px}'
 'table.wtbl td{padding:9px 10px;border-bottom:1px solid #efe7d8;vertical-align:top}'
 'table.wtbl a{color:#0E1520;text-decoration:none}'
 '@media(max-width:430px){.ph1{font-size:26px}}'
 'header .nv{display:flex;flex-wrap:nowrap;gap:0;justify-content:space-between;white-space:nowrap}header .nv a{font-size:12.5px!important;padding:12px 5px!important;min-height:44px;display:inline-flex;align-items:center}@media(max-width:400px){header .nv a{font-size:11.5px!important;padding:12px 3px!important}}'
 'header .logo{display:flex;justify-content:center}header .logo svg.mk{display:block;height:52px;width:auto;overflow:visible}@media(max-width:700px){header .logo svg.mk{height:46px}}'
 '</style>')
def esc(s): return html.escape(str(s),quote=True)
def desc_for(p,rows):
    nm=p.get('name') or ''
    dp=p.get('dept') or ''
    n=len(rows)
    tops=[r[1] for r in rows[:3]]
    seen=[];  [seen.append(t) for t in tops if t not in seen]
    if n==1: cnt='عمل واحد'
    elif n==2: cnt='عملان'
    elif n>2: cnt='%d أعمال'%n
    else: cnt=''
    d=nm
    if dp: d+='، '+dp
    d+='. '
    d+=(cnt+' مسجّلة') if cnt else 'صفحة مسجّلة'
    d+=' في دليل صنّاع السينما والدراما المصرية على سين ديوان'
    if seen: d+='، منها '+'، '.join(seen)
    return d+'.'
os.makedirs('p',exist_ok=True)
made=0; sizes=[]
for p in ppl:
    pid=p.get('id'); nm=p.get('name') or ''
    if not pid or not nm: continue
    rows=cred.get(pid,[])
    rows=[r for r in rows if isinstance(r,list) and len(r)>=4 and r[2] not in ('إعلان','أخرى')]
    rows=sorted(rows,key=lambda r:(-(int(r[0]) if str(r[0]).isdigit() else 0),str(r[1])))
    title=nm+' | Cine Diwan'
    d=desc_for(p,rows)
    can=SITE+'/p/'+urllib.parse.quote(pid)+'.html'
    img=(SITE+'/photos/w/'+pid+'.webp') if ('photos/w/'+pid+'.webp') in photos else (SITE+'/1-coverc.jpg')
    ph=''
    pm=PMAP.get(pid)
    sp=SPM.get(pid)
    if pm:
        ph='<div class="pimg" role="img" aria-label="%s" style="height:240px;background:url(/photos/%s) center top/cover no-repeat"></div>'%(esc(nm),esc(pm))
    elif isinstance(sp,str):
        ph='<div class="pimg" role="img" aria-label="%s" style="height:240px;background:url(/photos/%s) center top/cover no-repeat"></div>'%(esc(nm),esc(sp))
    elif isinstance(sp,(list,tuple)) and len(sp)>=2 and all(isinstance(x,int) for x in sp):
        a=int(sp[0]); b=int(sp[1])
        x=(b%8)/7*100; y=(int(b/8)/4*100)
        sprite='/photos/%d-%d-ph%02d.jpg'%(a+2,a+1,a)
        ph=('<div class="pimg" role="img" aria-label="%s" style="height:240px;background:'
            'url(/photos/w/%s.webp) center top/cover no-repeat,'
            'url(%s) %.4f%% %.4f%%/800%% 500%% no-repeat"></div>')%(esc(nm),esc(pid),sprite,x,y)
    elif ('photos/w/'+pid+'.webp') in photos:
        ph='<img class="pimg" src="/photos/w/%s.webp" alt="%s" width="180" height="240" loading="lazy">'%(esc(pid),esc(nm))
    else:
        ph='<div class="pimg" style="height:150px;display:flex;align-items:center;justify-content:center;font-family:Amiri,serif;font-size:44px;color:#5A6474;background:#F4F7FB">%s</div>'%esc(nm[:1])
    secs={}
    for y,t,ty,role in rows:
        secs.setdefault(role,[]).append((y,t,ty))
    body=[]
    for role,items in sorted(secs.items(),key=lambda kv:(-len(kv[1]),kv[0])):
        body.append('<div class="psec"><h2>%s</h2><table class="wtbl"><thead><tr><th>السنة</th><th>العمل</th><th>النوع</th></tr></thead><tbody>'%esc(role))
        for y,t,ty in items:
            k=wkey.get((t,ty,y))
            href=('/work.html?w='+urllib.parse.quote(k)) if k else None
            ttl=esc(t)+((' <span style="color:#5A6474;font-size:12.5px">(%s)</span>'%esc(y)) if y else '')
            cell=('<a href="%s">%s</a>'%(esc(href),ttl)) if href else ttl
            body.append('<tr><td>%s</td><td>%s</td><td>%s</td></tr>'%(esc(y) if y else '',cell,esc(ty)))
        body.append('</tbody></table></div>')
    meta=[p.get('dept') or '']
    n=p.get('n') or ''
    met=' • '.join([x for x in [p.get('dept') or '','%s عمل'%n if n else ''] if x])
    en=p.get('en') or ''
    page=('<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">'
      '<meta name="viewport" content="width=device-width,initial-scale=1">'
      '<title>%s</title><meta name="description" content="%s">'
      '<link rel="canonical" href="%s">'
      '<meta property="og:type" content="profile"><meta property="og:site_name" content="Cine Diwan">'
      '<meta property="og:locale" content="ar_EG"><meta property="og:title" content="%s">'
      '<meta property="og:description" content="%s"><meta property="og:url" content="%s">'
      '<meta property="og:image" content="%s">'
      '<meta property="og:image:width" content="1600">'
      '<meta property="og:image:height" content="900">'
      '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="%s">'
      '<meta name="twitter:description" content="%s"><meta name="twitter:image" content="%s">'
      '%s</head><body>%s<div class="pwrap"><h1 class="ph1">%s</h1>%s<p class="pmeta">%s</p>%s%s</div>%s<script src="../arnum.js" defer></script></body></html>')%(
        esc(title),esc(d),esc(can),esc(title),esc(d),esc(can),esc(img),esc(title),esc(d),esc(img),
        CSS,top,esc(nm),('<p class="pen">%s</p>'%esc(en)) if en else '',esc(met),ph,''.join(body),foot)
    open('p/%s.html'%pid,'w',encoding='utf-8').write(page)
    made+=1; sizes.append(len(page.encode('utf-8')))
sizes.sort()
print('pages',made,'avg KB',round(sum(sizes)/len(sizes)/1024,2),'max KB',round(sizes[-1]/1024,2),'total MB',round(sum(sizes)/1048576,1))
