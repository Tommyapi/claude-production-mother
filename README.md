# Production Mother

**Eight rules for Claude Code agents that do real work end to end. They are what was left after I ran a 1,400-word "god prompt" against the rules my agents actually follow.**

English | [简体中文](README.zh.md)

## The story

I run a one-person company. Claude Code agents handle most of the operations: outbound sales, content, websites, an API relay, customer bots. Over a few months they built up 17 rule files, one incident at a time.

Then I wrote the kind of prompt everyone shares: a 1,400-word "Universal AI Production Mother" with nine reasoning engines, ten dynamic routes, recursive needs trees and a closed verification loop. It reads great.

I pasted it into my agent and asked whether it should upgrade itself. Its answer:

- **About 80% was already in my rules**, written more concretely, and much of it backed by hooks and scripts rather than prose.
- **Three parts contradicted rules I had set on purpose.** The launcher asks the user to choose from a menu. "All key decisions stay with the user." My standing rule for a non-technical owner is the opposite: decide, don't ask.
- **"Nine reasoning engines" adds no behavior.** The model already reasons that way. Stacking abstract terms into always-loaded context dilutes the rules that do constrain it.
- **One idea was genuinely missing:** when something fails, find which *layer* failed (goal, knowledge, architecture, implementation, acceptance) and redo that layer instead of patching below it. That one went into my rules.

Long prompts are good at starting a chat. Short rules, each with a test and each tied to an incident, are what keep an agent working over many hours. This repo ships both.

## The eight rules

One file, [`CLAUDE.md`](CLAUDE.md), 83 lines. Each rule has a one-line test you can check in the agent's output.

| Rule | Prevents |
|---|---|
| **1. Find the real goal first** | Solving the symptom; building what was asked instead of what was needed |
| **2. Search before you build** | Reinventing tools that already exist; trusting outdated memory |
| **3. Decide. Stop only for what you can't undo or can't produce** | "Option A, B or C?"; false "I'm blocked" claims |
| **4. Prove it outside your own head** | "Done" with no evidence; treating `SENT` or exit 0 as success |
| **5. When it fails, find the layer** | Patches stacked on a broken approach |
| **6. The second time, mechanize** | The same mistake on repeat; rules that decay |
| **7. Nothing stale** | Pointing users at menus that no longer exist; following old files over new decisions |
| **8. Report the result** | Status reports full of process the user can't use |

Where each rule came from: [EXAMPLES.md](EXAMPLES.md). Two of them:

- A posting script printed `SENT` for a post that was over the character limit. The button was greyed out and nothing went out. Rule 4: a post counts only when you read it back from the public page.
- A safety hook "passed" 1,918 tool calls without running once, because it was registered with a bare `python` that resolved to nothing useful. Rule 6: test the enforcement too.

## The long prompt, for chat apps

[`prompts/production-mother.md`](prompts/production-mother.md) is the full 1,400-word prompt in English ([Chinese original](prompts/production-mother.zh.md)). Paste it into ChatGPT, Claude.ai or Gemini when you want a guided session that turns a vague idea into a prompt, an agent, a skill set, a workflow or a small app. Its menu-style launcher works well there, because in a chat you are present to answer.

For an agent that runs on its own, use the eight rules.

## Install

**Claude Code plugin (all projects)**

```text
/plugin marketplace add Tommyapi/claude-production-mother
/plugin install production-mother@production-mother
```

**CLAUDE.md (one project)**

```bash
# new project
curl -o CLAUDE.md https://raw.githubusercontent.com/Tommyapi/claude-production-mother/main/CLAUDE.md
# existing project: append
echo "" >> CLAUDE.md
curl https://raw.githubusercontent.com/Tommyapi/claude-production-mother/main/CLAUDE.md >> CLAUDE.md
```

**Codex and other agents that read AGENTS.md**

```bash
curl -o AGENTS.md https://raw.githubusercontent.com/Tommyapi/claude-production-mother/main/AGENTS.md
```

**Cursor:** copy [`.cursor/rules/production-mother.mdc`](.cursor/rules/production-mother.mdc) into your project's `.cursor/rules/`.

`CLAUDE.md` is the single source. `scripts/sync.py` generates the skill, the Cursor rule and `AGENTS.md` from it, and the tests fail if they drift.

## How to know it's working

- "Done" messages come with a command and its output, or a URL and a timestamp.
- Fewer questions you can't answer; the ones left are about money, data you'd lose, or something only you can do.
- "I'm blocked" comes with a list of places the agent checked.
- Fixes for repeated mistakes arrive as hooks, scripts or tests, not more paragraphs.
- Version numbers, prices and UI steps come with a date.

## Tradeoff

These rules favor autonomy and speed. They assume the agent may act without asking, short of irreversible money or data operations. If you want an agent that checks in before every step, keep rule 3 out, or narrow its stopping cases to fit your risk.

## Contributing

Add an incident, not an opinion. A new rule needs a real failure in `EXAMPLES.md`, a one-line test and room under the 120-line limit (`tests/test_repo.py` enforces it).

```bash
python scripts/sync.py
python -m unittest discover tests
```

## Support / 打赏

If this project saved you time, you can buy the author a coffee in crypto. Thank you!
如果这个项目帮到了你，欢迎用加密货币打赏支持，谢谢！

| Network | Asset | Address |
|---|---|---|
| TRON (TRC20) | USDT | `TNGdTwE6opH6rmUyoG1JUR7FSyEb4k273R` |
| Ethereum / BNB Chain / Polygon | USDT | `0x59c43144a862b351fa1086ae842d1327c9d91613` |
| Ethereum / Arbitrum / Base | ETH | `0x59c43144a862b351fa1086ae842d1327c9d91613` |
| Bitcoin | BTC | `1RS6tWXHregLfEsiPzVUCUBuhgDg5uTSV` |
| Solana | USDT | `HZguEXfTtLChNdJTxAYCbcGscaqikz8JYrEpUhEyeVd9` |

Please send only the listed asset on the listed network — other tokens or networks may be lost.
请按表中对应的网络转对应的币种，转错币种或网络可能无法找回。

## License

MIT. Built by [tommyapi.com](https://tommyapi.com).
