with open("popular-names.txt", "r") as f:
  N = 10
  lines = f.readlines()
  for i in range(-N, 0):
    print(lines[i].rstrip("\n"))

# 以下、UNIXコマンド
# !tail popular-names.txt
