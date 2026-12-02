def print_tab_replace(text):
  replaced = ""
  for i in range(len(text)):
    if '\t' == text[i]:
      replaced += " "
    else:
      replaced += text[i]
  print(replaced, end = "")

with open("popular-names.txt", "r") as f:
  for i in range(10):
    line = f.readline()
    print_tab_replace(line)

# 以下、UNIXコマンド
# !tr '\t' ' ' < popular-names.txt | head -n 10