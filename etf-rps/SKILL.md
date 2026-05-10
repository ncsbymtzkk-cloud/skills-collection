---
name: etf-rps
description: 查询ETF的相对强度排名(RPS)。默认显示RPS10前10名，支持RPS5/RPS20和自定义数量。
argument-hint: "[rps10|rps5|rps20] [topN]"
user-invocable: true
allowed-tools: Bash
---

查询 ETF 的 RPS（Relative Price Strength）相对强度排名。

## 使用方法

**默认查询 RPS10 前10名：**
```
/etf-rps
```

**指定周期：**
```
/etf-rps rps5     # RPS5 排名
/etf-rps rps20    # RPS20 排名
```

**指定数量：**
```
/etf-rps rps10 20   # RPS10 前20名
/etf-rps rps5 5     # RPS5 前5名
```

## 执行步骤

1. **运行脚本** — 执行 fetch.py，传入参数：
   ```bash
   python ~/.claude/skills/etf-rps/fetch.py $ARGUMENTS
   ```

2. **解读结果**：
   - RPS = 0~100 的百分位排名
   - **RPS 90+** = 市场前10%的强势标的
   - **RPS 80~90** = 较为强势
   - **RPS 50~80** = 中等
   - **RPS < 50** = 弱势

## 注意事项

- 数据来源于题牛牛网站 (117.72.9.71)
- 共覆盖约338只基金/ETF
- 需要网络连接
