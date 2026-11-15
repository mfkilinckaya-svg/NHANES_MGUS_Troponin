#!/bin/bash
# Downloads all public NHANES 1999–2004 files and linked mortality files used in this study into raw/.
# Usage (from the project folder):  bash scripts/00_download_data.sh
set -e
cd "$(dirname "$0")/.."
mkdir -p raw
while read -r url; do
  [ -z "$url" ] && continue
  f="raw/$(basename "$url")"
  if [ -f "$f" ]; then echo "exists  $f"; else echo "get     $f"; curl -sSfL -o "$f" "$url"; fi
done < raw/urls.txt
echo "Done: $(ls raw | wc -l) files in raw/"
