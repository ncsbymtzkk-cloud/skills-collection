# 思维操作系统合集

12个深度提炼的人物思维框架（Skills），涵盖**投资、科技、商业、认知**四大领域。基于女娲造人术（huashu-nuwa）标准流程，每个技能经过6维度调研→框架提炼→质量验证→双Agent精炼的全流程。

## 列表

| Skill | 人物 | 核心 | 行数 |
|-------|------|------|------|
| wujun-perspective | 吴军 | 6个心智模型、科技趋势、做减法 | 375 |
| zhangyizhen-perspective | 张翼轸 | 6个心智模型、ETF轮动、精分派 | 377 |
| wanweigang-perspective | 万维钢 | 7个心智模型、反常识、理工科思维 | 408 |
| chiyou-fengji-perspective | 持有封基 | 5个心智模型、轮动制胜、折价率 | ~350 |
| lixiaolai-perspective | 李笑来 | 7个心智模型、认知升级、长期主义 | ~370 |
| munger-perspective | 芒格 | 5个心智模型、逆向思考、认知偏误 | ~380 |
| naval-perspective | Naval | 5个心智模型、杠杆思维、财富与自由 | ~350 |
| liurun-perspective | 刘润 | 6个心智模型、底层逻辑、系统思维 | 434 |
| huashu-nuwa | 女娲造人术 | 蒸馏任意人物的思维框架 | — |
| etf-bias20 | ETF乖离率工具 | BIAS6/20/60计算 | — |
| etf-rps | ETF强度排名工具 | RPS10前10名 | — |
| wechat-article | 公众号文章提取 | — | — |

## 安装

```bash
# 方式1：npx（推荐）
npx skills add ncsbymtzkk-cloud/wujun-perspective
npx skills add ncsbymtzkk-cloud/buffett-perspective

# 方式2：复制到系统Skills目录
cp -r 技能名 ~/.claude/skills/

# 方式3：SkillHub（如已安装）
skillhub install https://github.com/ncsbymtzkk-cloud/技能名
```

## 调研流程

每个技能经过标准6步：
1. **Phase 0** — 需求确认 + 目录创建
2. **Phase 1** — 6个Agent并行调研（著作/对话/表达/他者/决策/时间线）
3. **Phase 2** — 框架提炼（心智模型三重验证）
4. **Phase 3** — SKILL.md构建
5. **Phase 4** — 质量验证（已知测试/边缘测试/风格测试）
6. **Phase 5** — 双Agent精炼

调研数据量：每个技能约2000-2500行，总计约25000行。
