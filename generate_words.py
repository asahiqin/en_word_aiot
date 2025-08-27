from ecdict.stardict import *
import time
from tqdm import tqdm
from ollama import chat,ChatResponse
from pathlib import Path
import os
import json
from shutil import rmtree
WORDS_PATH = Path("src/words/")
ALL_WORDS = Path("src/words/all")
GK_WORDS = Path("src/words/gk.json")
ZK_WORDS = Path("src/words/zk.json")
OXFORD_WORDS = Path("src/words/oxford.json")
MAPPING_PATH  = Path("src/words/mapping.json")
try:
    rmtree(WORDS_PATH)
    os.mkdir(WORDS_PATH)
    os.mkdir(ALL_WORDS)
    data={"words":{"a":[],
    "b":[],
    "c":[],
    "d":[],
    "e":[],
    "f":[],
    "g":[],
    "h":[],
    "i":[],
    "j":[],
    "k":[],
    "l":[],
    "m":[],
    "n":[],
    "o":[],
    "p":[],
    "q":[],
    "r":[],
    "s":[],
    "t":[],
    "u":[],
    "v":[],
    "w":[],
    "x":[],
    "y":[],
    "z":[]}}
    with open(MAPPING_PATH, "w+", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)
    with open(GK_WORDS, "w+", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)
    with open(ZK_WORDS, "w+", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)
    with open(OXFORD_WORDS, "w+", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)
except Exception as e:
    print(e)
print(WORDS_PATH)
start_time = time.time()
star_dict = DictCsv("ecdict/ecdict.csv")
count = star_dict.count()
def generate_message(w: str) -> list:
    return [
      {
        'role': 'system',
        'content': '请将用户输入的单词归类到所属的类别，并只输出类别名称,不需要任何修饰,使用英语。',
      },
      {
          'role':'user',
          "content":w
      }
    ]
def get_type(w:str) -> str:
    response: ChatResponse = chat(model='gemma3:4b', messages=generate_message(w), think=False)
    return response['message']['content']
gk_word = 0
zk_word = 0
oxford = 0

def handle_word(w: dict):
    word:str = w["word"]
    add_to_type(word, w["tag"], w["oxford"])
    data:dict = {"word": w["word"], "translation": w["translation"], "exchange": w["exchange"]}
    file_name = ALL_WORDS / Path(f"{word[0].lower()}.json")
    old_data = {"data": [], "words":[]}
    try:
        with open(file_name, "r", encoding="utf-8") as f:
            old_data = json.load(f)
            old_data["words"].append(word)
            old_data["data"].append(data)
    except FileNotFoundError:
        old_data["words"].append(word)
        old_data["data"].append(data)
    with open(file_name, "w", encoding="utf-8") as f:
        json.dump(old_data, f, ensure_ascii=False)

def add_to_type(w: str, t: str, oxford: bool):
    def add(w, path: Path):
        with open(path, "r", encoding="utf-8") as f:
            old_data = json.load(f)
            old_data["words"][word["word"][0].lower()].append(word["word"])
        with open(path, "w", encoding="utf-8") as f:
            json.dump(old_data, f, ensure_ascii=False)
    if ("gk" in t):
        add(w, GK_WORDS)
    if ("zk" in t):
        add(w, ZK_WORDS)
    if (oxford):
        add(w, OXFORD_WORDS)

for i in tqdm(range(0,count)):
    word = star_dict.query(i)
    need_handle = [False, False, False]
    if "gk" in word["tag"]:
        gk_word += 1
        need_handle[0] = True
    if "zk" in word["tag"]:
        zk_word += 1
        need_handle[1] = True
    if word["oxford"]:
        oxford += 1
        need_handle[2] = True
    if any(need_handle):
        with open(MAPPING_PATH, "r", encoding="utf-8") as f:
            old_data = json.load(f)
            old_data["words"][word["word"][0].lower()].append(word["word"])
        with open(MAPPING_PATH, "w", encoding="utf-8") as f:
            json.dump(old_data, f, ensure_ascii=False)
        handle_word(word)

end_time = time.time()
print(f"高考词汇共{gk_word}")
print(f"中考词汇共{zk_word}")
print(f"牛津核心词共{oxford}")
print("总耗时: {:.2f}秒".format(end_time - start_time))
