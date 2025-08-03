import os

# 输入输出文件路径
input_path = r"D:\实习资料\part-r-00000.txt"
output_path = r"D:\实习资料\top20.txt"

# 创建一个字典用来存储词频
word_freq = {}

# 读取文件并解析词频
with open(input_path, 'r', encoding='utf-8') as file:
    for line in file:
        # 从 右边开始 以 '\t'（制表符）为分隔符，最多分割 1 次，返回一个列表。
        # parts = line.strip().rsplit('\t', 1)  # 防止word中带有\t
        parts = line.strip().split() #也可以
        if len(parts) == 2:
            word, count = parts
            try:
                word_freq[word] = int(count)
            except ValueError:
                continue  # 跳过无法解析的行

# 获取前20个高频词
# sorted(...): 返回排序后的新列表（不改变原始数据）；
# word_freq.items()：将字典转化为一个 (key, value) 元组组成的列表；
# key=lambda x: x[1]: 告诉排序函数——根据每个元组的第 2 项（即词频）来排序；
# reverse=True: 降序排序（即词频大的排在前面）。

top_20 = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:20]

# 写入到输出文件
with open(output_path, 'w', encoding='utf-8') as f:
    for word, count in top_20:
        f.write(f"{word}\t{count}\n")

print("Top 20 高频词已写入：", output_path)
