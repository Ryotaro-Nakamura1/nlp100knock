text = """
メロスは激怒した。
必ず、かの邪智暴虐の王を除かなければならぬと決意した。
メロスには政治がわからぬ。
メロスは、村の牧人である。
笛を吹き、羊と遊んで暮して来た。
けれども邪悪に対しては、人一倍に敏感であった。
"""

# !pip install -q fugashi unidic-lite

import fugashi

tagger = fugashi.Tagger()
rows = [
    [
        word.surface,
        word.feature.pos1,
        word.feature.pos2,
        word.feature.pos3,
        word.feature.pos4,
        word.feature.orthBase
        if word.feature.orthBase and word.feature.orthBase != "*"
        else word.surface,
    ]
    for word in tagger(text)
]

for i in range(len(rows)):
  if rows[i][1] == "動詞":
    print("語句：" + rows[i][0])