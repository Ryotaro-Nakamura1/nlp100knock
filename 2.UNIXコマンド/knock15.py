def return_count_lines(text):
  count = text.count("\n")
  return count

def create_files(text, N, lines):
  file_text = ""
  tmp = 0
  upper_limit = lines // N
  lower_limit = 0
  for i in range(N):
    if i == N - 1: # !!
      upper_limit = lines # !!
    for k in range(lower_limit, upper_limit):
      file_text += text[k]
    with open("file" + str(i) + ".txt", "w") as output_file:
      print(file_text, file = output_file, end = "")
    file_text = ""
    lower_limit += lines // N
    upper_limit += lines // N

with open("popular-names.txt", "r") as f:
  texts = f.read()
  lines = return_count_lines(texts)
  lines_texts = texts.splitlines(keepends = True) # f.read()で渡されたものを疑似的にf.readline()で渡されたものに変換
  N = 10
  create_files(lines_texts, N, lines)

# 以下、UNIXコマンド
# !split -n l/10 popular-names.txt out_file_