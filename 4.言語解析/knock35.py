from spacy import displacy

for sent in doc.sents:
  if sent.text.strip() == "メロスは激怒した。":
    displacy.render(sent, style="dep", jupyter=True)
    break