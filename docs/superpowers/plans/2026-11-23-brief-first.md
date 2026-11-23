# Brief First Implementation Plan

**Goal** — 把有边界的需求访谈作为可安装 Skill 发布。

**Architecture** — 一个可独立复制的 Markdown Skill，直接利用宿主对话历史。仓库外层提供安装说明、许可证与可重复运行的对话评测。

**Tech stack** — Agent Skills、Markdown、Git。

**Spec** — [首版设计](../specs/2026-11-23-brief-first-design.md)

## 全局约束

默认最多三问，每轮一个决定，明确任务可零问。预算属于整个任务。用户可调整上限，也可随时结束。

## 审查重点

已有答案、一次回答消除多个疑点、用户委托、预算耗尽和只澄清不实施。评估真实回复的行为，接受语义相同的表达。

## 实施与验证

- [x] 写出 `skills/brief-first/SKILL.md`，定义候选问题的筛选、排序、预算和交付简报。
- [x] 在 `evals/README.md` 提供分离的测试输入与判据，包含研究与软件实例。将输入和 Skill 单独交给独立会话，记录结果。
- [x] 写出中文 `README.md`、两段对话与 MIT `LICENSE`。从临时目录按文档安装并检查复制后的 Skill。
- [x] 验证 frontmatter、文档链接与提交文件。创建公开 GitHub 仓库并从远端读回版本。
