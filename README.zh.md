# 生产母体 Production Mother

**给 Claude Code 智能体的 8 条干活规则：从接需求到交付全程自己干完。这是我拿一份 3000 字的「神级提示词」去对照智能体真正在执行的规则之后，最后留下来的东西。**

[English](README.md) | 简体中文

## 起因

我一个人开公司，大部分运营交给 Claude Code 智能体：外贸获客、内容、网站、API 中转站、客服机器人。几个月下来，它们身上攒了 17 份规则文件，每一条都对应一次真出过的事。

后来我写了一份大家爱转的那种提示词：《通用智能生产母体》，3000 字，九大推理引擎、十条动态路由、需求递归树、闭环验证，读起来很过瘾。

我把它贴给自己的智能体，问它要不要照着升级自己。它的回答是：

- **大约八成本来就有**，而且写得更具体，很多条有 hook 和脚本强制执行，不只是文字。
- **有三处和我特意定的规矩冲突**：开场让用户做选择题；「所有关键决策由用户掌握」。我给不懂技术的老板定的规矩正好相反：自己拍板，别问。
- **「九大推理引擎」不会改变任何行为**。模型本来就会这么想，把抽象词堆进常驻上下文，只会稀释真正有约束力的规则。
- **真正缺的只有一条**：失败时先判断错在哪一层（目标、知识、架构、实现、验收标准），回到那一层重做，不在下层打补丁。这条加进了我的规则。

长提示词适合开一场对话；要让智能体连着干好几个小时，靠的是一条条带检查、带出处的短规则。这个仓库两样都给。

## 8 条规则

一个文件 [`CLAUDE.md`](CLAUDE.md)，83 行。每条规则都带一句「检查方法」，可以直接对着智能体的输出核对。

| 规则 | 防的是 |
|---|---|
| **1. 先找真实目标** | 治症状不治病；做了用户说的，没做用户要的 |
| **2. 先搜再造** | 重复造轮子；相信过时的记忆 |
| **3. 自己拍板，只在不可逆或必须本人时停** | 「方案 A/B/C 你选」；假的「我卡住了」 |
| **4. 拿外部证据证明** | 没证据就说做完；把 `SENT`、退出码 0 当成功 |
| **5. 失败先定层** | 在坏方案上叠补丁 |
| **6. 第二次就做成机制** | 同一个错反复犯；文字规则慢慢失效 |
| **7. 不用过时信息** | 指用户去点已经不存在的菜单；照旧文件不照新决定 |
| **8. 只汇报结果** | 汇报里全是用户用不上的过程 |

每条的来历见 [EXAMPLES.md](EXAMPLES.md)。

## 长提示词（给聊天应用用）

[`prompts/production-mother.zh.md`](prompts/production-mother.zh.md) 是完整中文原版（[英文版](prompts/production-mother.md)）。贴进 ChatGPT、Claude.ai、Gemini、豆包，就能把一个模糊的想法做成提示词、智能体、Skills、工作流或小应用。它那个选择题式的开场在聊天里挺好用，因为你人就在对话框前面。

要让智能体自己跑，用那 8 条规则。

## 安装

**Claude Code 插件（所有项目生效）**

```text
/plugin marketplace add Tommyapi/claude-production-mother
/plugin install production-mother@production-mother
```

**单个项目**

```bash
curl -o CLAUDE.md https://raw.githubusercontent.com/Tommyapi/claude-production-mother/main/CLAUDE.md
```

**Codex 等读 AGENTS.md 的智能体**：下载 `AGENTS.md`。**Cursor**：把 `.cursor/rules/production-mother.mdc` 放进项目的 `.cursor/rules/`。

## 怎么看出它起作用了

- 说「做完了」时附带命令和输出，或者网址和时间。
- 你答不上来的问题少了，剩下的都和钱、会丢的数据或只有你本人能做的事有关。
- 说「卡住了」时会列出查过哪些地方。
- 同一个错第二次出现时，修法是 hook、脚本或测试，而不是再加一段文字。
- 版本号、价格、操作路径后面都带日期。

## 取舍

这套规则偏向自主和速度：除了不可逆的花钱、删数据，默认智能体可以自己动手。如果你希望每一步都先问你，就别用第 3 条，或者按你的风险把停下来的情况放宽。

## Support / 打赏

如果这个项目帮到了你，欢迎用加密货币打赏支持，谢谢！请按表中对应的网络转对应的币种，转错币种或网络可能无法找回。

| Network | Asset | Address |
|---|---|---|
| TRON (TRC20) | USDT | `TNGdTwE6opH6rmUyoG1JUR7FSyEb4k273R` |
| Ethereum / BNB Chain / Polygon | USDT | `0x59c43144a862b351fa1086ae842d1327c9d91613` |
| Ethereum / Arbitrum / Base | ETH | `0x59c43144a862b351fa1086ae842d1327c9d91613` |
| Bitcoin | BTC | `1RS6tWXHregLfEsiPzVUCUBuhgDg5uTSV` |
| Solana | USDT | `HZguEXfTtLChNdJTxAYCbcGscaqikz8JYrEpUhEyeVd9` |

## 许可

MIT。作者 [tommyapi.com](https://tommyapi.com)。
