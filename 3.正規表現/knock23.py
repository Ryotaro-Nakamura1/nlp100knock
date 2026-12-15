import json
import re

with open("jawiki-country.json", "r") as f:
  for line in f:
    record = json.loads(line)
    if record['title'] == "イギリス":
      break

record_list = record['text'].splitlines()
for i in range(len(record_list)):
  if re.search(r"==", record_list[i]):
    answer = re.search(r"^([=]{2,})(.*?)\s*\1$", record_list[i])
    level = len(answer.group(1)) - 1
    print(f"{answer.group(2)}　レベル：{level}")