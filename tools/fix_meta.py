#!/usr/bin/env python3
"""Add/normalise canonical + OG/Twitter meta on three pages."""
import io, os, sys

root = sys.argv[1] if len(sys.argv) > 1 else '.'

def rd(p):
    with io.open(os.path.join(root, p), encoding='utf-8') as f:
        return f.read()

def wr(p, s):
    with io.open(os.path.join(root, p), 'w', encoding='utf-8') as f:
        f.write(s)

BASE = 'https://cinediwan.github.io/'
IMG = BASE + '1-coverc.jpg'

# 1) work.html: canonical keeps only ?w=
p = 'work.html'
s = rd(p)
old = "if(/person\\.html$/.test(location.pathname)&&m){return 'https://cinediwan.github.io/p/'+encodeURIComponent(decodeURIComponent(m[1]))+'.html';}return h;}"
new = ("if(/person\\.html$/.test(location.pathname)&&m){return 'https://cinediwan.github.io/p/'+"
       "encodeURIComponent(decodeURIComponent(m[1]))+'.html';}"
       "var w=location.search.match(/[?&]w=([^&]+)/);"
       "if(/work\\.html$/.test(location.pathname)&&w){return 'https://cinediwan.github.io/work.html?w='+w[1];}"
       "return h;}")
if old in s:
    s = s.replace(old, new); wr(p, s); print('work.html: canonical narrowed to ?w=')
elif new in s:
    print('work.html: already patched')
else:
    print('work.html: PATTERN NOT FOUND'); sys.exit(1)

# 2) role.html: add canonical/og/twitter + runtime url
p = 'role.html'
s = rd(p)
anchor = '<title>الدور | Cine Diwan</title>'
block = (anchor +
  '<link rel="canonical" href="' + BASE + 'role.html">'
  '<meta property="og:type" content="website">'
  '<meta property="og:site_name" content="Cine Diwan">'
  '<meta property="og:locale" content="ar_EG">'
  '<meta property="og:title" content="الدور | Cine Diwan">'
  '<meta property="og:url" content="' + BASE + 'role.html">'
  '<meta property="og:image" content="' + IMG + '">'
  '<meta name="twitter:card" content="summary_large_image">'
  '<meta name="twitter:title" content="الدور | Cine Diwan">'
  '<meta name="twitter:image" content="' + IMG + '">'
  '<script>addEventListener("load",function(){var r=location.search.match(/[?&]r=([^&]+)/);'
  'var u="' + BASE + 'role.html"+(r?"?r="+r[1]:"");'
  'var c=document.querySelector(\'link[rel=canonical]\');if(c)c.setAttribute("href",u);'
  'var set=function(sel,v){var e=document.querySelector(sel);if(e)e.setAttribute("content",v)};'
  'set(\'meta[property="og:url"]\',u);'
  'set(\'meta[property="og:title"]\',document.title);'
  'set(\'meta[name="twitter:title"]\',document.title);});</script>')
if 'rel="canonical"' in s:
    print('role.html: already has canonical')
elif anchor in s:
    s = s.replace(anchor, block, 1); wr(p, s); print('role.html: canonical/og/twitter added')
else:
    print('role.html: ANCHOR NOT FOUND'); sys.exit(1)

# 3) work-ahlam-sultan-elmansi.html: self canonical + og/twitter
p = 'work-ahlam-sultan-elmansi.html'
s = rd(p)
anchor = '<title>أحلام سلطان المنسي | Cine Diwan</title>'
url = BASE + p
block = (anchor +
  '<link rel="canonical" href="' + url + '">'
  '<meta property="og:type" content="video.movie">'
  '<meta property="og:site_name" content="Cine Diwan">'
  '<meta property="og:locale" content="ar_EG">'
  '<meta property="og:title" content="أحلام سلطان المنسي | Cine Diwan">'
  '<meta property="og:url" content="' + url + '">'
  '<meta property="og:image" content="' + IMG + '">'
  '<meta name="twitter:card" content="summary_large_image">'
  '<meta name="twitter:title" content="أحلام سلطان المنسي | Cine Diwan">'
  '<meta name="twitter:image" content="' + IMG + '">')
if 'rel="canonical"' in s:
    print(p + ': already has canonical')
elif anchor in s:
    s = s.replace(anchor, block, 1); wr(p, s); print(p + ': canonical/og/twitter added')
else:
    print(p + ': ANCHOR NOT FOUND'); sys.exit(1)

# 4) role.html: re-apply og:title/twitter:title after the page JS sets the title
p = 'role.html'
s = rd(p)
old_set = ('set(\'meta[property="og:title"]\',document.title);'
           'set(\'meta[name="twitter:title"]\',document.title);});</script>')
new_set = ('setTimeout(function(){set(\'meta[property="og:title"]\',document.title);'
           'set(\'meta[name="twitter:title"]\',document.title);},800);});</script>')
if old_set in s and 'setTimeout(function(){set(' not in s:
    s = s.replace(old_set, new_set, 1); wr(p, s); print('role.html: og:title now re-applied after render')
else:
    print('role.html: title re-apply skipped')
