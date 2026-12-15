import json
import re
import urllib.parse
import urllib.request

with open("jawiki-country.json", "r") as f:
  for line in f:
    record = json.loads(line)
    if record['title'] == "イギリス":
      break

answer_dict = {}
removed_dict = {}

record_list = record['text'].splitlines()
for i in range(len(record_list)):
  if re.search(r"^|", record_list[i]):
    for key, val in re.findall(r"^\|\s*([^=|\s][^=]*?)\s*=\s*(.+?)\s*$", record['text'], flags=re.MULTILINE):
      answer_dict[key] = val

flag_val = ""
for k, v in answer_dict.items():
  if k.strip() == "国旗画像":
    flag_val = v
    break

filename = re.sub(r"^\[\[(?:ファイル|File):", "", flag_val, flags=re.I)
filename = filename.split("|")[0].replace("]]", "").strip()

print("国旗画像フィールド:", repr(flag_val))
print("ファイル名:", filename)

if filename:
  params = {"action": "query", "format": "json", "prop": "imageinfo", "iiprop": "url", "titles": "File:" + filename,}
  api_url = ("https://ja.wikipedia.org/w/api.php?" + urllib.parse.urlencode(params))
  req = urllib.request.Request(api_url, headers={"User-Agent": "ColabStudyBot/1.0 (contact@example.com)"})
  res = json.loads(urllib.request.urlopen(req).read().decode("utf-8"))
  pages = res.get("query", {}).get("pages", {})
  print("APIのpages:", pages)
  urls = [p["imageinfo"][0]["url"] for p in pages.values() if "imageinfo" in p]
  print("国旗URL:", urls)