# 风机叶片的转频积冰辨别与加热验证

fixtures/program.txt 保存工位规程。fixtures/records.json 保存与之对应的合成设备能力及记录。

## 交换约定

vector 为相对键相的 [实部,虚部]，phaseCandidates 为保留的扇区编号。rpmRange 不同不得直接比较。heatBudget 单位瓦分。iceFall 仅表示镜头捕获落下的合成颗粒，需实际叶位才能归属。pitchProbeTicks 与热等待形成真实窗口占用。

## 读取资料

fixtures/wire.json 含两次 TCP 连接的分片，十六进制内容拼接后为 UTF-8 的换行分隔 JSON。测试只用回环地址重新传送字节。channel 标明记录种类，session 是来源局部键，record 为原记录。分片边界没有消息含义。

使用 Python 3.11.2 和标准库。运行 python3 -m unittest discover 核对输入及回环通信，运行 python3 read_input.py 查看输入摘要。读取入口也接受同结构资料目录。manifest.json 保存规程和记录原件的 SHA-256。
