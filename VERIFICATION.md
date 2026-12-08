# The GPS Has No Idea Where You Are — V3 构建与验证报告（2026-12-08）

比赛：`u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52`
（奖池 $2.00，付费 3 名 #1 $1.00 / #2 $0.60 / #3 $0.40；终审 round 3 截止 2026-12-08 19:20 CST）
状态：V3 构建与本地验证完成，**未提交**。提交必须等 LI 确认（每交必经 LI 确认规则）。
已交 2/6：V1 `01a25073`（R1 第 2829/3070 名、340593 分）、V2 `01a2536d`（R2 第 96/3816 名、633676 分）。

构建依据：`~/workspace/makefun/gps-v3-gap-analysis-20261208.md`（R2 同簇信号：91 名湖句与
95 名死胡同句靠平静指令直达具体灾难略胜 V2；V2 弱项为 frankly/we 评论腔漏气、第二拍
"excellent time" 抽象无新画面、loop 家族拥挤。V3 改用 confident wrong turn + 路况播报腔
事实型反转，落点异于湖/死胡同/loop）。

## 参赛句（103 字符，已写入 main.py）

> In 400 metres, turn right onto the motorway. The motorway is still a field, so traffic should be light.

备选（未写入）：桥没了版 "Continue straight for 14 miles. The bridge is missing, but the route is unchanged."（82 字符）。

选择理由（逐条过评委五条）：标准距离指令开场（播报腔最纯）；400 米后右转进田野的具体
画面第一读落地；机器把「高速还是田」用路况腔说成「车流应很通畅」= cheerful confidence
事实型反转；无 recalculating 陈词、无 frankly/we 评论腔；未建道路家族新鲜且异于同簇
湖/死胡同落点。事实自洽：田野无车流故通畅逻辑成立；无真实地点/人物断言。

## 交付文件（~/workspace/makefun/gps-src-v3/）

| 文件 | 大小 | SHA256 |
|---|---|---|
| main.py | 1,720 B | `957dcd30371855d350f0bd0381cc6692143028f43a405c67957e9fe3d349ee16` |
| README.md | 2,575 B | `608342e18ac024682b22eaeae860148dd7245437ce33cab7593400518b3cf6b7` |
| LICENSE | 1,089 B | `71d13c48eb935d5d10d07a2908da53383b0ba494b607630c960d891b5dc2af7b` |
| VERIFICATION.md | 本文件 | 自身哈希见构建汇报（文件内无法自含最终哈希） |

entry.txt 成品内容哈希（grader-sim 实测）：`466f6adbf98346ed97deef2027781d57b04b30fb57746733da7768e3dc41ecbc`
（104 B = 103 字符 + 行尾换行）。

测交纪律（第 16 条）：以上为最终成品哈希；任何改动视为新版本，须逐行审查后
完整重跑全量验证并更新本表；提交前校验提交文件与已过审文件 SHA256 一致。

README 徽章：三个 live 徽章（比赛 / rank / reward）与比赛链接照 V1/V2 格式，
仓库段 `belalharlos357-bot/the-gps-has-no-idea-where-you-are`（沿用同仓）。

## CCode 说明（如实记录）

CCode 网页登录被 Turnstile 拦截（2026-12-07 17:26 CST，V1 记录）。本场 V3 代码与
参赛句由 builder 本机亲手著述（入口文件三条真写入：初版写入 + 自检增补 + 回读校验
增补，均未重写 SENTENCE 块），不假装 CCode 生成。

## 验证门逐项结果（2026-12-08 实测，全过）

### 1. gate 自检 — 通过
1. UTF-8 可编码 ✓
2. 字符数 103（1–200 内）✓
3. 单行无 \n / \r ✓
4. 非空白 ✓
5. 可打印 ASCII、句号结尾 ✓

### 2. grader-sim 两轮 — 通过（只读 bot 副本 chmod 444/555、cwd=/、env -i PATH=/usr/bin:/bin、单 CPU taskset -c 0）
6. 第 1 轮退出码 0，entry.txt 逐字节一致（104 B），哈希 `466f6adb…ecbc` ✓
7. 第 2 轮退出码 0，entry.txt 逐字节一致，哈希同上 ✓
8. 打印路径与实际输出路径一致 ✓
9. 耗时（精确入口 python3 main.py，单 CPU，5 次实跑）：最大 0.040 秒，
   为 60 秒预算的 0.07%，远低于 50% 红线（30 秒）✓

### 3. 对抗检查 — 通过
10. 深层目录 a/b/c 不存在：自动创建并写入一致 ✓
11. 重复运行幂等：两次 entry.txt 哈希不变 ✓
12. cwd 独立性：cwd=只读 bot 目录相对路径运行通过 ✓
13. 未设 MAKEFUN_OUTPUT_DIR：默认写 /output/entry.txt 实测逐字节一致（测试后已清理）✓
14. 自检边界：空串、201 字符、含 \n、含 \r、非 ASCII、无句号、首空格均被写前拒绝 ✓
15. py_compile 通过；仅标准库 `import os`，无网络、无第三方依赖 ✓
16. 脚本从不写入自身目录（只写 MAKEFUN_OUTPUT_DIR），只读 /bot 下可运行 ✓

### 4. 逐行审查（main.py 成品，43 行）— 通过
- docstring：用途与只读 bot 契约明确 ✓
- `import os`：唯一依赖，标准库 ✓
- SENTENCE：与主推句逐字一致（103 字符）✓
- check_sentence：空、>200 字符、首尾空白、\n/\r、句号、可打印 ASCII、UTF-8
  编码逐项拦截，常量被改坏时写前即报错、不产出无效 entry ✓
- main：先自检、再取 MAKEFUN_OUTPUT_DIR（默认 /output）、makedirs(exist_ok=True)、
  以 utf-8 + newline="\n" 写入句子加行尾换行、回读逐字节校验、打印目标路径 ✓
- 入口守卫标准写法；无硬编码源码路径、无副作用文件 ✓

## 待主控事项（本报告不执行）
1. 决策包摆 LI（V3 主推句 + 差距分析 + 本验证结果），LI 点头才提交第 3 次，赶终审 19:20 CST。
2. 提交前防撞核查（平台我方条目须仍为 2 条）+ 校验测交 SHA256 一致。
3. Force_Last 对冲：若 V3 提交后 dev 评级明显弱于 V2，截止前可用 `final` 命令指回 V2 `01a2536d`。
