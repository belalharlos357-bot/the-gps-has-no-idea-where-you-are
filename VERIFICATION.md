# The GPS Has No Idea Where You Are — 构建与验证报告（2026-12-07）

比赛：`u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52`
（奖池 $2.00，付费 3 名 #1 $1.00 / #2 $0.60 / #3 $0.40；截止 2026-12-08 19:20 CST；
盲评 R1 截止 2026-12-08 03:19 CST，R2 2026-12-08 11:19 CST，终轮 2026-12-08 19:20 CST）
状态：构建与本地验证完成。**未提交、未建仓推送、未改 loop-state.json。**
建仓、打包与提交待主控摆决策包、LI 确认后进行（单场 ≤6 次、每交必经 LI 确认）。

构建依据：`~/workspace/makefun/gps-gap-analysis-20261207.md`（规则核实、前十差距、
候选句与验证门）。交付物口径：新仓库 main.py 写 /output/entry.txt，
UTF-8、1–200 字符、单行非空白，sealed gate 给 Valid 1/0。

## 交付文件（~/workspace/makefun/gps-src/）

| 文件 | 大小 | SHA256 |
|---|---|---|
| main.py | 1,038 B | `30e566096c61ebc94884eab1effc9df6c9db842eba79a2f327d0be5fef8983e9` |
| README.md | 2,284 B | `56261a11f999736232b208aad155c464dece802191498cac2155efb2507aa25f` |
| LICENSE | 1,089 B | `71d13c48eb935d5d10d07a2908da53383b0ba494b607630c960d891b5dc2af7b` |
| VERIFICATION.md | 本文件 | 自身哈希见 builder 汇报（文件内无法自含最终哈希） |

entry.txt 成品内容哈希（沙盒实测）：`5efdb3b451d5978dec796a3d4e7a441ca639b5eb26b77b4e040c77fdc259a14a`
（106 B = 105 字符 + 行尾换行）。

测交纪律（第 16 条）：以上为最终成品哈希；任何改动视为新版本，须逐行审查后
完整重跑全量验证并更新本表；提交前校验提交文件与已过审文件 SHA256 一致。

README 徽章说明：三个 live 徽章（比赛 / rank / reward）与比赛链接已按
Astral 先例格式写入。rank/reward 徽章 URL 中的仓库段暂用
`belalharlos357-bot/the-gps-has-no-idea-where-you-are`（仓库尚未创建）；
建仓时仓库名须与此一致，或改 README 仓库段后重跑验证并更新哈希。

## 参赛句

主推（已写入 main.py，105 字符）：

> Make a U-turn where possible. Where not possible, we will simply call this the new route and tell no one.

取舍：主推句以标准播报句式开场、机器主动改写现实（行动者 + 硬反转），
五条评委标准全覆盖；备选 2（40 分钟原地打转，116 字符）第二句略跳出设备
播报腔，备选 3（已到达 nowhere，100 字符）「已到达」反转属第一反应区、
新鲜度弱于主推。只交一条彩票线，不批量。

## CCode 说明（如实记录）

CCode 网页登录于 2026-12-07 17:26 被 Turnstile 拦截未解（Astral 同日记录，
简报已载明）。本场代码为单行写入、参赛句由差距分析简报产出，按 Astral
先例由 builder 本机亲手著述（入口文件两条真写入：初版写入 + 自检函数
增补），不假装 CCode 生成。

## 验证门逐项结果（2026-12-07 20:10 CST 前后实测）

### 1. gate 自检 — 通过
- UTF-8 可编码 ✓；字符数 105（1–200 内）✓；句中无 \n / \r（单行）✓；
  非空白 ✓；源码含完整主推句两段 ✓

### 2. 沙盒模拟 — 通过
- 交付文件复制到只读临时目录（文件 chmod 444），cwd=/，
  `env -i PATH=/usr/bin:/bin` + MAKEFUN_OUTPUT_DIR 指向临时目录运行
- 退出码 0；entry.txt 存在且与期望内容逐字节一致（106 B，
  sha256 `5efdb3b4…259a14a`）；输出单行（splitlines 仅主推句、
  恰一个行尾 \n）；打印路径与实际输出路径一致

### 3. 对抗检查 — 通过
- 输出目录不存在（深层嵌套 a/b/c）：自动创建并写入一致 ✓
- 重复运行幂等：两次运行 entry.txt 哈希不变（`5efdb3b4…259a14a`）✓
- 换行注入：输出恰一个 \n 且在行尾、无 \r，句中无换行 ✓
- cwd 独立性：cwd=只读源码目录、相对路径 `python3 main.py` 运行通过 ✓
- 未设 MAKEFUN_OUTPUT_DIR：默认写 /output/entry.txt 实测逐字节一致
  （测试后已清理该文件）✓
- py_compile 通过；仅标准库 `import os`，无网络、无第三方依赖 ✓

合计 18 项检查全部通过（验证脚本首轮 17 项 + 默认路径补测 1 项）。

### 4. 逐行审查（main.py 成品，31 行）— 通过
- L1–L3 shebang / 编码声明 / docstring：仅标准库、用途明确 ✓
- L4 `import os`：唯一依赖，标准库 ✓
- L6–L9 SENTENCE 两段拼接：与主推句逐字一致（段间空格在第一段尾）✓
- L12–L20 check_sentence：UTF-8 编码、长度 1–200、拒 \n/\r、拒空白，
  异常信息明确；常量被改坏时写前即报错、不产出无效 entry ✓
- L23–L29 main：先自检、再取 MAKEFUN_OUTPUT_DIR（默认 /output，与
  Astral 平台约定一致）、makedirs(exist_ok=True)、以 utf-8 + newline="\n"
  写入句子加行尾换行、打印目标路径 ✓
- L31–L32 入口守卫标准写法；无硬编码绝对源码路径、无副作用文件 ✓

## 待主控事项（本报告不执行）
1. 决策包摆 LI（主推句 + 两备选 + 本验证结果 + 付费 3 名/全场 910+ 提交的
   期望说明），LI 点头才建仓提交第 1 次，赶 R1 2026-12-08 03:19 CST。
2. 建仓（开赛后、公开仓）：仓库名与 README 徽章段对齐（见上）；
   About 设网站=比赛链接、标签 makefun/ai-agents/bounties/code；
   提交带 --keypair 签名，提交前校验测交 SHA256 一致。
3. R1 出分后看名次与上下差距再定 V2，不预交占位版。
