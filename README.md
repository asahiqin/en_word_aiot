# EnWordAiot
## 英语学习工具	

## 功能/待办
- [x] 搜索单词  
- [x] 单词分类  
- [ ] 学习与复习单词  

## 构建
此项目考虑到优化等等，需要使用Python脚本来生成大量的重复代码

> 为什么要这么做？  
> 虽然小米手环有10M内存，但加载近500kb的数据直接进内存很明显是不明智的行为，更何况还有查找单词时索引消耗的时间  
> 所以重复代码是由于小米手环的quickapp的js引擎并没有实现动态引入功能，而引入的无奈之举  
> 好消息是，这种优化带来了近乎100%的速度提升，坏消息是，包体更大了，而且由于细小文件的增多，在安装时会很慢

当然，还有需要把引入的ECDICT仓库近70万词转换成json文件以便读取

- 准备
``` shell
git clone --recurse-submodules https://github.com/asahiqin/en_word_aiot.git # 克隆仓库及子模块
cd en_word_aiot # 进入目录
yarn # 安装nodejs依赖
python3 -m venv .venv # 创建Python虚拟环境
source .venv/bin/activate # 进入Python虚拟环境
pip install -r requirements.txt # 安装构建用依赖
```

- 生成文件
``` shell
python generate_words.py # 生成单词数据
python generate_detail.py # 生成quickapp中查找单词详细信息的界面
```

- 编译
``` shell
python build.py
```
