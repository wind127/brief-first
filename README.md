# Brief First · Ask the right question before writing code

**“Export my orders.” If there are two orders, should the CSV have one row or two?**

**English** · [简体中文](README.zh-CN.md) · [Install in Codex](#use-brief-first-in-codex) · [Sample conversations](#two-sample-conversations) · [Skill instructions](skills/brief-first/SKILL.md) · [MIT](LICENSE)

![privacy](https://img.shields.io/badge/privacy-local--first-007f72?style=flat-square) [![target](https://img.shields.io/badge/target-Codex%20Skill-3265bc?style=flat-square)](skills/brief-first/SKILL.md) [![license](https://img.shields.io/badge/license-MIT-536579?style=flat-square)](LICENSE) [![Quality](https://github.com/wind127/brief-first/actions/workflows/quality.yml/badge.svg)](https://github.com/wind127/brief-first/actions/workflows/quality.yml)

Give Codex a feature request or an experiment to design. Brief First reads the material you already have, asks only about choices that would change the result, then writes a brief with an acceptance example. By default it asks one question at a time, up to three. If the requirements are clear, you get the brief straight away.

[![Two March orders for ¥120 and ¥80. Finance gets two rows. A monthly summary shows a single March total of ¥200.](docs/images/order-brief.svg)](#two-sample-conversations)

## Use Brief First in Codex

**Paste this installation prompt into Codex.**

```text
Install and verify the Skill using the README at https://github.com/wind127/brief-first. Ask only for missing settings and show me how to invoke it.
```

Use `skill-installer` to install [skills/brief-first](skills/brief-first/) from this repository, or copy the entire folder to your Codex skills directory (default `~/.codex/skills/`). If a folder with the same name exists, keep it and compare the versions first. Installation requires no extra key or access to your project files.

Check that the installed `brief-first/SKILL.md` contains `name: brief-first` and report the install path. Restart Codex, type `$` in a new chat and look for `brief-first`. If Codex hasn't reloaded the skill yet, tell the user that a restart is still needed to verify it. Append your request to this line.

```text
$brief-first Turn the following request into a brief with testable acceptance criteria. Hold off on writing code.
```

**Try the order example.** See which question Codex asks.

```text
$brief-first I need to export orders. We already have an orders table and a download button. The format is CSV. Ask at most one question and give me an acceptance example. Don't write code yet.
```

A useful question is “Will finance reconcile individual orders, or will managers look at monthly totals?” If finance needs one row per order matching the current filters, with just the order ID and amount, the example above should produce two rows, A102 and A103. To continue straight into implementation, replace “Don't write code yet” with “Implement it once the requirements are clear.”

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
