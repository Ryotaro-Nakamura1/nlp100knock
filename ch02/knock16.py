import random

with open("popular-names.txt", "r") as f:
  lines = f.readlines()

random.shuffle(lines)

with open("shuffled.txt", "w") as f:
  f.writelines(lines)

# 以下、UNIXコマンド
# !shuf popular-names.txt > output_shuffled.txt