import json
import re

with open("jawiki-country.json", "r") as f:
  for line in f:
    record = json.loads(line)
    if record['title'] == "イギリス":
      break

record_list = record['text'].splitlines()
for i in range(len(record_list)):
  if re.search(r"\[\[ファイル:", record_list[i]):
    answer = re.search(r"\[\[(?:ファイル|File):([^|\]]+)(?:\|.*?)?\]\]", record_list[i])
    print(answer.group(1))