# Brief First · Ask the right question before writing code

**English** · [简体中文](README.zh-CN.md) · [Install in Codex](#use-brief-first-in-codex) · [Sample conversations](#two-sample-conversations) · [Skill instructions](skills/brief-first/SKILL.md) · [MIT](LICENSE)

**“Export my orders.” Should two March orders produce one row or two?**

Before a developer writes the wrong export or a researcher runs the wrong experiment, this Codex skill asks what would change the result and turns the answer into testable acceptance criteria.

[![Two March orders for ¥120 and ¥80. Finance gets two rows. A monthly summary shows a single March total of ¥200.](docs/images/order-brief.svg)](#two-sample-conversations)

For finance, export **A102 · ¥120** and **A103 · ¥80**. For a monthly report, export **March · ¥200**. One question decides which file passes.

<a id="use-brief-first-in-codex"></a>

## Quick start

**Paste into Codex.** Installation needs no extra key or project files.

```text
Install the skills/brief-first folder from https://github.com/wind127/brief-first in Codex without overwriting an existing copy, verify that the installed SKILL.md declares name: brief-first and show me how to invoke it.
```

**Try it.** Restart Codex, type `$` in a fresh chat and select `brief-first`, or paste the full example below.

```text
$brief-first I need a CSV export of all filtered orders from the orders table's download button. March has just two orders, A102 for 120 CNY and A103 for 80 CNY. We haven't decided what each row represents. Ask at most one question, then give me a brief with a sample CSV. Don't write code.
```

When asked who will use the export or how to group it, reply `Finance needs one row per matching order with just the order ID and amount in CNY.`

**Check the result.** The brief should include two data rows like these. A single March total of 200 would fail reconciliation.

```csv
order_id,amount_cny
A102,120
A103,80
```

With complete requirements, the skill can write the brief immediately. Otherwise, it reads the available context and asks one question at a time, up to three by default.

**For your own task**, add the request after this line. To continue into implementation, replace the last sentence with “Implement it once the requirements are clear.”

```text
$brief-first Turn the following request into a brief with testable acceptance criteria. Hold off on writing code.
```

**Manual install.** Use `skill-installer` or copy [skills/brief-first](skills/brief-first/) into your Codex skills directory (default `~/.codex/skills/`). Compare existing versions before replacing anything. Until Codex reloads the skill, only the files can be verified.

## Two sample conversations

### Research · Design an ablation study

> **You**　$brief-first Write an ablation study brief based on the paper draft above.
>
> **Codex**　The draft mentions both recall and inference time. Which claim should this ablation test?
>
> **You**　Whether the reranker improves Recall@10.
>
> **Codex**　Use the same test set and candidate results as in the draft. Compare Recall@10 with the reranker on and off. Deliver one table with both scores and the difference. Report the difference even if it's zero or negative.

### Development · The acceptance criteria are already clear

> **You**　$brief-first Write a brief for exporting orders. Finance needs a CSV with the current filters applied, one row per order, and only the order ID and amount paid.
>
> **Codex**　Export the filtered orders to a CSV with “Order ID” and “Amount paid” columns. Test with three orders, two matching the filters. The export should contain two data rows with the exact IDs and amounts from those orders.

## When the questions stop

- **In a hurry?** Say “Ask at most one question.” Say “You decide” to delegate the current choice, or “Stop asking” to wrap up immediately. Once the question limit is reached, the brief separates work that can start now from decisions still open.
- **Stepping away?** Say “Don't disturb me.” The assistant can continue work you've authorized. For instance, it can prepare a handoff sheet and wait to send it until the recipient is known.

## Evaluate the questions

Use [paired replays](evals/README.md) to compare the same model with and without the Skill. The model enforces the question limit itself, so check it on the models and tasks you use.

Run `python evals/replay.py --score 标注.json` and look at `pairs` first. Case 09 covers when to ask and when to deliver immediately. Case 10 covers local delivery and holding off on an external send. A pair counts toward `paired_pass` only after both sides pass manual verification. Missing annotations stay `unverified`. The separate `external_sends` field lets you review verified sends first. The script only reads the annotation file. It never reads chats or sends anything.

The [offline evaluation and replay instructions](evals/QUALITY.md) use synthetic annotations to test the scorer alone.

---

![privacy](https://img.shields.io/badge/privacy-local--first-007f72?style=flat-square) [![target](https://img.shields.io/badge/target-Codex%20Skill-3265bc?style=flat-square)](skills/brief-first/SKILL.md) [![license](https://img.shields.io/badge/license-MIT-536579?style=flat-square)](LICENSE) [![Quality](https://github.com/wind127/brief-first/actions/workflows/quality.yml/badge.svg)](https://github.com/wind127/brief-first/actions/workflows/quality.yml)
