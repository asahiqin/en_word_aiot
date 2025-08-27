import os
from shutil import rmtree
from pathlib import Path
from time import sleep
CODE = """
<import name="appbar" src="../../../components/appbar"></import>
<template>
  <div class="page">
   <scroll scroll-y="{{true}}" class='content-{{device}}'>
    <div class='card'>
      <text class='card__title'>{{word}}</text>
    </div>
    <div class='card'>
      <text class='card__title'>{{translation}}</text>
    </div>
    <div class='card'>
      <text class='card__title' for="{{exchange}}">{{$item.desc}}:{{$item.word}}</text>
    </div>
   </scroll>
    <appbar title="{{word}}"></appbar>
  </div>
</template>

<script>
import words from "../../../words/all/###.json"

function fetch_word(word){
    let index = 0
    index = words["words"].indexOf(word)
    return words.data[index]
}

export default {
  protected:{
    word:""
  },
  private: {
    device: "",
    screen_type: "",
    translation: "",
    exchange: []
  },
  onInit(){
    this.device = this.$app.$def.device.device
    this.screen_type = this.$app.$def.device.screen_type
  },
  onShow(){
    const data = fetch_word(this.word)
    this.translation = data["translation"]
   this.handle_exchange(data["exchange"])
  },
  handle_exchange(exchange){
    const describe_map = {
      "p": "过去式",
      "d": "过去分词",
      "i": "现在分词",
      "3": "第三人称单数",
      "r": "形容词比较级",
      "t": "形容词最高级",
      "s": "名词复数形式",
      "0": "Lemma"
    }
    if(exchange == ""){
      return 0;
    }
    const kind = exchange.split("/")
    for(var l of kind){
      const s = l.split(":")
      const code = s[0]
      try {
        const desc = describe_map[code]
        this.exchange.push({
          desc: desc,
          word: s[1]
        })
      }catch{
        continue
      }

    }
  }
}
</script>

<style lang="scss">
@use "../../../material/base.scss";
@use "../../../material/app_bar.scss";
@use "../../../material/card.scss";
</style>


"""
DETAIL_PATH = Path("./src/pages/detail")
rmtree(DETAIL_PATH)
sleep(1)
os.mkdir(DETAIL_PATH)
for i in "abcdefghijklmnopqrstuvwxyz":
    os.mkdir(DETAIL_PATH / i)
    with open(DETAIL_PATH / i / f"{i}.ux", "w+", encoding="UTF-8") as f:
        f.write(CODE.replace("###", f"{i}"))
    print('''"pages/detail/###": {
            "component": "###"
            },'''.replace("###", i))
