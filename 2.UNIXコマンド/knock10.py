def print_count_lines(text):
  count = text.count("\n")
  print(count)

with open("popular-names.txt", "r") as f:
  print_count_lines(f.read())

# 以下、UNIXコマンド
# !wc -l popular-names.txt