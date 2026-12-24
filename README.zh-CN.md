# Brief First · 让 Codex 在开工前问对问题

**“帮我做个订单导出。”同样两笔订单，导出一行算对，还是两行算对？**

[English](README.md) · **简体中文** · [一键安装](#在-codex-中使用) · [看两段对话](#两段对话示例) · [查看 Skill 指令](skills/brief-first/SKILL.md) · [MIT](LICENSE)

![privacy](https://img.shields.io/badge/privacy-local--first-007f72?style=flat-square) [![target](https://img.shields.io/badge/target-Codex%20Skill-3265bc?style=flat-square)](skills/brief-first/SKILL.md) [![license](https://img.shields.io/badge/license-MIT-536579?style=flat-square)](LICENSE) [![Quality](https://github.com/wind127/brief-first/actions/workflows/quality.yml/badge.svg)](https://github.com/wind127/brief-first/actions/workflows/quality.yml)

用 Codex 写功能或设计实验时，让 Brief First 先读已有材料，只追问会改变结果的选择，再给出一份带验收样例的需求简报。默认一次问一项，最多三项，信息齐全就直接交付。

[![验收示例。三月两笔订单分别为 120 元和 80 元，财务版保留两行明细，按月汇总版只显示三月合计 200 元。](docs/images/order-brief.svg)](#两段对话示例)

## 在 Codex 中使用

**一键安装 Prompt**　复制给 Codex。

```text
按 https://github.com/wind127/brief-first 的 README.zh-CN.md 安装并验证 Skill，缺配置再问我，给我调用方式。
```

**安装与验收**　用 `skill-installer` 安装仓库里的 [skills/brief-first](skills/brief-first/)，或把这个文件夹完整复制到 Codex 的技能目录（默认 `~/.codex/skills/`）。已有同名目录时保留原件，先核对版本差异。安装时无需另配密钥，不读取项目资料。

核对安装后的 `brief-first/SKILL.md` 中有 `name: brief-first`，返回安装路径。重启 Codex，在新对话输入 `$`，找到 `brief-first` 后，把自己的需求接在下面这行后面。若尚未重新加载，请明确告知还需重启验证。

```text
$brief-first 帮我把以下需求整理成可验收的简报，先别写代码。
```

**可选练习**　用上图的订单场景，看看它会问什么。

```text
$brief-first 我要做订单导出，已有订单表和下载按钮，格式固定为 CSV。最多问一题，给出验收示例，先别写代码。
```

值得问的是“这张表是给财务逐笔对账，还是给管理层看月度合计？”如果回答“财务要按当前筛选结果逐笔对账，只要订单号和金额”，用图中的数据验收，就应当看到 A102 和 A103 两行。想接着做，把“先别写代码”换成“需求明确后直接实现”。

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
