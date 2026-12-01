import json, re, sys, time

a = sys.argv[1:]
force = '--force' in a
a = [x for x in a if x != '--force']

try:
    j = json.load(open('version.json', encoding='utf-8'))
except Exception:
    j = {"version": 1, "name": "1.0", "notes": ["First release"], "force": False, "date": ""}

v_raw = str(j.get('version', 1)).strip()
m = re.match(r'^(\d+)', v_raw)
cur_v = int(m.group(1)) if m else 1
next_v = cur_v + 1

j['version'] = next_v
j['name'] = f'1.{next_v - 1}'
j['notes'] = [n.strip() for n in ' '.join(a).split('|') if n.strip()] or ['Bug fixes']
j['force'] = force
j['date'] = time.strftime('%d-%m-%Y')

h = open('index.html', encoding='utf-8', errors='ignore').read()
h = re.sub(r'APP_VER=\d+', f'APP_VER={next_v}', h)
open('index.html', 'w', encoding='utf-8').write(h)
json.dump(j, open('version.json', 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
print(f"Release v{j['name']} (build {next_v}) ready.")
