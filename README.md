# The GPS Has No Idea Where You Are

[![make.fun · The GPS Has No Idea Where You Are](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/belalharlos357-bot/the-gps-has-no-idea-where-you-are/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/belalharlos357-bot/the-gps-has-no-idea-where-you-are/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

比赛链接：https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52

## 作品说明

一句话，GPS 设备对迷路司机平静播报：

> In 200 metres, turn left. You have been turning left for 47 minutes, and frankly, we are making excellent time.

- 标准导航播报句式开场（"In 200 metres, turn left"），听起来像导航仪真会说的话
- 具体数字灾难：已经左转了 47 分钟——画面第一读就落地，不用想第二层
- 笑点不在承认迷路，而在机器把原地打转夸成「进展极好」——cheerful confidence 的硬反转，机器是行动者，不是受害者
- 全程没有 "recalculating" 类陈词

## 运行方式

评判入口（仅标准库，Python 3）：

```bash
python3 main.py   # 把台词写到 $MAKEFUN_OUTPUT_DIR/entry.txt（未设则 /output/entry.txt）并打印路径
```

输出为单行 UTF-8 文本（111 字符 + 行尾换行），符合 sealed gate 的
1–200 字符、单行非空白口径；写入前程序会自检长度与单行约束。

## 文件清单

- `main.py` — 评判入口：自检台词后写入 entry.txt
- `README.md` — 本文件（live 徽章与比赛链接）
- `LICENSE` — MIT
- `VERIFICATION.md` — 本地验证记录与成品哈希
