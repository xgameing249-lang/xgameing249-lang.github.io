import re
h=open('index.html',encoding='utf-8',errors='ignore').read()
calls={}
for m in re.finditer(r'<(\w+)([^>]*?)onclick="([^"]*)"([^>]*)>(.*?)</\1>',h,flags=re.S):
    txt=re.sub(r'<[^>]+>','',m.group(5)).strip()[:25]
    for f in re.findall(r'([A-Za-z_$][\w$]*)\s*\(',m.group(3)):
        if f in('if','function','event','document','getElementById','click','stopPropagation'):continue
        calls.setdefault(f,set()).add(txt)
dead=[]
for f,t in calls.items():
    if not re.search(r'function\s+'+re.escape(f)+r'\b|\b'+re.escape(f)+r'\s*=\s*(function|\(|async)|window\.'+re.escape(f)+r'\s*=',h):
        dead.append((f,list(t)[:2]))
print('TOTAL handlers:',len(calls),'| MISSING:',len(dead))
for f,t in dead:print(' X',f,t)
print('--- menu bina onclick ---')
for m in re.finditer(r'<span class="ae-menu"([^>]*)>(.*?)</span>',h):
    if 'onclick' not in m.group(1):print(' -',m.group(2))
