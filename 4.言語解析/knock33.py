# !pip install -U ginza ja-ginza

import spacy
import ginza

nlp = spacy.load("ja_ginza")
doc = nlp(text)

spans = list(ginza.bunsetu_spans(doc))
bunsetu_rows = []

for i in range(len(spans)):
    span = spans[i]
    target_idx = -1
    for j in range(len(spans)):
        target_span = spans[j]
        if target_span.start <= span.root.head.i < target_span.end:
            if i != j:
                print(f"{span.text}\t{target_span.text}")
            break
    bunsetu_rows.append([span.text, span.root.pos_, target_idx])