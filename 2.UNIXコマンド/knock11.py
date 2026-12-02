with open("popular-names.txt", "r") as f:
  N = 10
  lines = f.readlines()
  for i in range(N):
    print(lines[i].rstrip("\n"))

# 以下、UNIXコマンド
# !head popular-names.txt