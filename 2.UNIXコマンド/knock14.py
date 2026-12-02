with open("popular-names.txt", "r") as f:
  for i in range(10):
    line = f.readline()
    print(str(i) + "行1列目:" + line.split('\t')[0])

# 以下、UNIXコマンド
# !cut -f 1 popular-names.txt | head -n 10