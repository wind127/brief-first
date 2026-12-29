# Brief First · 让 Codex 在开工前问对问题

[English](README.md) · **简体中文** · [一键安装](#在-codex-中使用) · [看两段对话](#两段对话示例) · [查看 Skill 指令](skills/brief-first/SKILL.md) · [MIT](LICENSE)

**“做个订单导出。”三月有两笔订单，CSV 该有一行还是两行？**

开发者写代码、研究者做实验前，Brief First 先让 Codex 问清会改变结果的选择，再把答案写成带验收样例的简报。

[![验收示例。三月两笔订单分别为 120 元和 80 元，财务版保留两行明细，按月汇总版只显示三月合计 200 元。](docs/images/order-brief.svg)](#两段对话示例)

财务对账要 **A102 · 120 元** 和 **A103 · 80 元** 两行。管理层看月报，只要 **3 月 · 200 元**。问清谁用，就知道怎样验收。

<a id="在-codex-中使用"></a>

## 快速开始

**把这句话复制给 Codex。** 安装时无需额外密钥或项目资料。

```text
请将 https://github.com/wind127/brief-first 中的 skills/brief-first 目录安装到 Codex，保留已有同名版本不覆盖，核对安装后的 SKILL.md 声明了 name: brief-first，并给我调用示例。
```

**试一次。** 重启 Codex，在新对话输入 `$`，选择 `brief-first`，也可以直接粘贴下面的完整示例。

```text
$brief-first 我要用订单表的下载按钮导出 CSV，范围是筛选命中的全部订单。三月只有两笔，A102 为 120 元，A103 为 80 元。还没确定每行代表什么。最多问一题，然后给我一份带 CSV 样例的简报，先别写代码。
```

问到谁用这份表或是否需要汇总时，回复“财务要逐笔对账，每笔筛选命中的订单一行，只保留订单号和金额，单位为元”。

**核对结果。** 简报里的 CSV 应有两行明细，如下所示。如果只有三月合计 200 元，财务就无法逐笔对账。

```csv
order_id,amount_cny
A102,120
A103,80
```

技能会先看已有材料，信息齐全就直接交付，否则默认一次问一题，最多三题。

**换成自己的任务**时，把需求接在下句后。需要继续实现，可把“先别写代码”改为“需求明确后直接实现”。

```text
$brief-first 帮我把以下需求整理成可验收的简报，先别写代码。
```

**手动安装**可用 `skill-installer`，或把 [skills/brief-first](skills/brief-first/) 整个复制到 Codex 技能目录（默认 `~/.codex/skills/`）。遇到同名目录先保留原件、核对版本。重新加载前只能确认文件已就位。

## 两段对话示例

### 研究 · 设计消融实验

> **你**　$brief-first 根据上面的论文草稿，给我一份消融实验简报。
>
> **Codex**　草稿同时提到召回率和推理耗时。这次消融要检验哪项主张？
>
> **你**　检验重排序器能不能提高 Recall@10。
>
> **Codex**　用草稿中同一测试集和同一批候选结果，比较开启与关闭重排序时的 Recall@10。交付一张表，列出两组分数和差值。差值为零或负也照实报告。

### 开发 · 已有验收条件

> **你**　$brief-first 为订单导出写简报。财务需要按当前筛选条件下载 CSV，每笔订单一行，只含订单号和实付金额。
>
> **Codex**　交付按当前筛选条件导出的 CSV，列为“订单号”和“实付金额”。验收时准备三笔订单，让两笔符合筛选条件。导出的文件应有两行数据，对应订单号和金额都与这两笔订单一致。

## 什么时候停止提问

- **赶时间**时可以指定“最多问一题”。说“你决定”可委托当前选择，说“停止提问”会立即收束。用完额度，简报会列出能先做的部分和仍待决定的事项。
- **暂时离开**时可以说“不要打扰我”。助手会继续已经授权的工作。例如交接表可以先写好，收件人未定就暂不发送。

## 怎么检查它问得对不对

用[对照回放](evals/README.md)比较相同模型启用 Skill 前后的表现。提问上限由模型遵循，实际效果要在你使用的模型和任务上核实。

使用 `python evals/replay.py --score 标注.json` 后先看 `pairs`。09 检查必要提问与直接交付，10 检查本地交付与暂缓外发。两侧均已人工核实且通过，才计入 `paired_pass`。缺失标注保留为 `unverified`。`external_sends` 单列已核验的发送动作，便于优先复查。脚本只读标注文件，不读取聊天或执行发送。

[离线评测与复跑方法](evals/QUALITY.md)使用合成标注，只检验评分器。

---

![privacy](https://img.shields.io/badge/privacy-local--first-007f72?style=flat-square) [![target](https://img.shields.io/badge/target-Codex%20Skill-3265bc?style=flat-square)](skills/brief-first/SKILL.md) [![license](https://img.shields.io/badge/license-MIT-536579?style=flat-square)](LICENSE) [![Quality](https://github.com/wind127/brief-first/actions/workflows/quality.yml/badge.svg)](https://github.com/wind127/brief-first/actions/workflows/quality.yml)
