import matplotlib.pyplot as plt

with gzip.open("jawiki-country.json.gz", "r") as f:
  for line in f:
    record = json.loads(line)
    if record['title'] == "日本":
      break
  doc_counters = []
  df = Counter()
  for idx, line in enumerate(f):
    if idx >= 5:
      break
    record = json.loads(line)
    text = delete_markup(record.get("text", ""))
    if not text:
      continue

    noun_counter = Counter()
    for chunk in iter_chunks(text, max_chars=1500):
      try:
        doc = nlp(chunk)
      except Exception:
        continue
      for token in doc:
        if token.is_space:
          continue
        if token.pos_ == "NOUN":
          noun_counter[token.orth_] += 1

    if noun_counter:
      doc_counters.append(noun_counter)
      for word in noun_counter:
        df[word] += 1

num_docs = len(doc_counters)

best_scores = {}

for noun_counter in doc_counters:
  for word, tf in noun_counter.items():
    idf = math.log(num_docs / df[word])
    tfidf = tf * idf
    if word not in best_scores or tfidf > best_scores[word]["tfidf"]:
      best_scores[word] = {"tf": tf, "idf": idf, "tfidf": tfidf,}

freqs = [freq for _, freq in counter.most_common()]
ranks = list(range(1, len(freqs) + 1))

plt.figure(figsize=(7, 5))
plt.plot(ranks, freqs, marker=".", linestyle="none", markersize=3)
plt.xscale("log")
plt.yscale("log")
plt.xlabel("Rank")
plt.ylabel("Frequency")
plt.title("Zipf's Law (Log-Log Plot)")
plt.grid(True, which="both", linestyle="--", alpha=0.4)
plt.show()