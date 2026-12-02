with open("popular-names.txt", "r") as f:
  lines = f.readlines()

sorted_lines = sorted(lines, key=lambda line: int(line.split("\t")[2]), reverse = True)  # !!

with open("sorted.txt", "w") as f:
  f.writelines(sorted_lines)

# 以下、UNIXコマンド
# !sort -t$'\t' -k 3,3nr popular-names.txt