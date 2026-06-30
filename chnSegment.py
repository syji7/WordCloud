# coding:utf-8

from collections import Counter
from os import path
import jieba
jieba.load_userdict(path.join(path.dirname(__file__),'userdict//userdict.txt')) # 导入用户自定义词典

# 加载停用词表（停用词、标点、空白等在分词后被过滤）
_stopwords = set()
_stopwords_path = path.join(path.dirname(__file__), 'userdict//stopwords.txt')
if path.exists(_stopwords_path):
    with open(_stopwords_path, encoding='utf-8') as _f:
        for _line in _f:
            _w = _line.strip()
            if _w:
                _stopwords.add(_w)

def word_segment(text):
    '''
    通过jieba进行分词并通过空格分隔,返回分词后的结果
    分词后会过滤停用词、空白和纯标点符号
    '''

    jieba_word = jieba.cut(text, cut_all=False) # cut_all是分词模式，True是全模式，False是精准模式，默认False
    # 过滤停用词、空白和纯标点
    data = []
    for word in jieba_word:
        w = word.strip()
        if not w:  # 跳过空白
            continue
        if w in _stopwords:  # 跳过停用词
            continue
        # 跳过纯标点（不含任何汉字/字母/数字的词）
        if not any(c.isalnum() for c in w):
            continue
        data.append(w)

    # 计算每个词出现的频率，并存入txt文件
    dataDict = Counter(data)
    with open('doc//词频统计.txt', 'w', encoding='utf-8') as fw:
        for k, v in dataDict.items():
            fw.write("%s,%d\n" % (k, v))

    # 返回过滤后的分词结果（空格分隔）
    return ' '.join(data)
