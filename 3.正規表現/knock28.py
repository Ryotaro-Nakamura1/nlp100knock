import json
import re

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
for key, val in answer_dict.items():
  text = val
  text = re.sub(r"'{2,5}", "", text)
  text = re.sub(r"\[\[[^\[\]|]+\|([^\[\]]+)\]\]", r"\1", text)
  text = re.sub(r"\[\[([^\[\]|]+)\]\]", "", text)
  text = re.sub(r"\{\{|\}\}", "", text)
  removed_dict[key] = text
print(removed_dict)