from collections import Counter
import gzip
import json
import spacy
import re

def delete_markup(input):
  output = re.sub(r"'{2,5}", "", input)
  output = re.sub(r"\[\[[^\[\]|]+\|([^\[\]]+)\]\]", r"\1", output)
  output = re.sub(r"\[\[([^\[\]|]+)\]\]", "", output)
  output = re.sub(r"\{\{|\}\}", "", output)
  return output

def iter_chunks(text, max_chars=1500):
  buf = ""
  for line in text.splitlines():
    line = line.strip()
    if not line:
      continue
    for i in range(0, len(line), max_chars):
      part = line[i : i + max_chars]
      if len(buf) + len(part) + 1 > max_chars:
        if buf:
          yield buf
        buf = part
      else:
        buf = f"{buf}\n{part}" if buf else part
  if buf:
    yield buf

counter = Counter()
nlp = spacy.load("ja_ginza")

with gzip.open("jawiki-country.json.gz", mode="r") as f:
  for limit, line in enumerate(f):
    if limit >= 5:
      break
    record = json.loads(line)
    text = delete_markup(record.get("text", ""))
    if not text:
      continue

    for chunk in iter_chunks(text, max_chars=1500):
      try:
        doc = nlp(chunk)
      except Exception:
        continue
    for token in doc:
      if token.is_space:
        continue
      if token.pos_ == "NOUN":
        counter[token.orth_] += 1

for word, freq in counter.most_common(20):
  print(f"{word}\t{freq}")