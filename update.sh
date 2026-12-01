#!/data/data/com.termux/files/usr/bin/bash
cd ~/aivideobox || exit 1
[ -f release.py ] || { echo "release.py nahi mila. Pehle updater patch chalao."; exit 1; }
cp index.html backups/index_$(date +%d%m_%H%M).html
python3 release.py "$@" || exit 1
if [ -d .git ]; then
  git add -A
  git commit -m "update $(date +%d-%m-%Y_%H:%M)" -q
  git push -q && echo "✅ Upload ho gaya. Users ko update dikhega."
else
  echo "⚠ Git nahi laga hai. Folder ko hosting par manually upload karo."
fi
