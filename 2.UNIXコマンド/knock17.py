def return_count_lines(text):
  count = text.count("\n")
  return count

with open("popular-names.txt", "r") as f:
  texts = f.read()
  lines = return_count_lines(texts)
  lines_texts = texts.splitlines(keepends = True)
  output_list = []
  for i in range(lines):
    output_list.append(lines_texts[i].split('\t')[0])
  output_set = set(output_list)
  print(output_set)

# 以下、UNIXコマンド
# !cut -f 1 popular-names.txt | sort | uniq