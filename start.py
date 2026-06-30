# coding:utf-8

import json
from os import path
import chnSegment
import plotWordcloud


def load_chat_data(file_path):
    '''
    读取 JSONL 格式的聊天数据，提取每条消息的文本内容并拼接
    每行格式: {"speaker":"男","text":"消息内容"}
    '''
    messages = []
    with open(file_path, encoding='utf-8') as f:
        for line_no, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
                text = obj.get('text', '')
                if text:
                    messages.append(text)
            except json.JSONDecodeError as e:
                print('第 %d 行解析失败: %s' % (line_no, e))
    return ' '.join(messages), len(messages)


if __name__ == '__main__':
    d = path.dirname(__file__)
    chat_file = path.join(d, 'doc//聊天数据.txt')

    # 读取 JSONL 聊天数据
    text, count = load_chat_data(chat_file)
    print('共读取 %d 条聊天记录，文本长度 %d 字' % (count, len(text)))

    # 中文文本先进行分词
    seg_text = chnSegment.word_segment(text)

    # 生成全图式词云（使用阿里巴巴普惠体，填满整个矩形画面）
    plotWordcloud.generate_wordcloud(seg_text, output_name='聊天词云_全图.png', full=True, width=1600, height=900)
    print('词云已生成: Images/聊天词云_全图.png')
