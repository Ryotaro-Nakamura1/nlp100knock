for i in range(1, len(rows) - 1):
  if rows[i - 1][1] == "名詞" and rows[i][0] == "の" and rows[i + 1][1] == "名詞":
    print("名詞句：" + rows[i - 1][0] + rows[i][0] + rows[i + 1][0])