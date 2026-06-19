# 🔧 Refactor Skill to Spec — Hermes 技能重构规范化助手

[![Version](https://img.shields.io/badge/version-1.1.0-blue.svg)](SKILL.md)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](SKILL.md)
[![Python](https://img.shields.io/badge/python-3.8%2B-brightgreen)](scripts/validate_skill.py)
[![Hermes](https://img.shields.io/badge/Hermes-Skill-purple)](https://hermes-agent.nousresearch.com)

---

## 📖 概述

**Refactor Skill to Spec** 是一个专为 [Hermes Agent](https://hermes-agent.nousresearch.com) 设计的技能（Skill），用于将超大或不合规的技能重构为**同行匹配（peer-matched）格式**——即 `SKILL.md` 控制在 8,000–15,000 字符，详细内容分解到 `references/` 和 `scripts/` 目录中。

当技能在长期迭代过程中积累了过多的内联代码、重复的决策树、零散的修复笔记，导致 `SKILL.md` 膨胀到 25k–50k 字符时，本工具能帮助你将混乱还原为结构，将臃肿收束为精炼。

> 重构不是重写，而是让信息以正确的形状存在。

---

## ✨ 功能特性

- **🧹 `SKILL.md` 瘦身** — 将 >20k 字符的超大技能文件压缩至 8–15k 同行标准范围
- **📂 内容因子化** — 将内联代码、CSS 修复、长表格、深层规则拆解到 `references/` 和 `scripts/`
- **✅ 内置验证脚本** — 提供 `scripts/validate_skill.py`，一行命令检查 frontmatter、文件大小、必需章节、引用完整性
- **📋 7 步标准化工作流** — 从调查 → 加载规范 → 规划拆分 → 编写 → 验证 → 发布的完整流程
- **🔁 去重与单源真相** — 识别并消除跨章节重复的决策树、规则表，确保每个知识点只有一个权威来源
- **📌 版本管理** — 重构后自动建议 major 版本提升，附带规范的 Changelog 格式
- **🌐 SkillHub 发布就绪** — 重构完成后可直接对接 SkillHub 发布流程

---

## 🚀 快速开始

### 前置要求

- Hermes Agent（已安装并配置好）
- Python 3.8+（用于运行验证脚本）
- 需要重构的 Hermes 技能目录

### 安装

该技能已随 Hermes Agent 预装。如未安装，可通过以下方式获取：

```bash
# 从本地加载
skill_view name=refactor-skill-to-spec

# 或从 GitHub 克隆
git clone https://github.com/yunxiafei/refactor-skill-to-spec.git ~/.hermes/skills/refactor-skill-to-spec/
```

### 基本使用

1. **确定需要重构的技能目录**

   ```bash
   SKILL_DIR=~/.hermes/skills/<类别>/<技能名称>
   ```

2. **检查当前技能大小**

   ```bash
   wc -c $SKILL_DIR/SKILL.md
   ```

3. **触发现代化重构**

   在 Hermes 对话中，描述你的需求：
   - "请按规范整理这个技能"
   - "把这个技能标准化"
   - "提炼成标准 skill"

4. **运行验证**

   ```bash
   python scripts/validate_skill.py /path/to/新/SKILL.md
   ```

---

## 🎯 使用场景

### 何时使用

| 场景 | 说明 |
|------|------|
| 📏 **SKILL.md 超过 20k 字符** | 同行标准范围为 8–15k，超出后阅读和维护成本急剧上升 |
| 📝 **内容自然增长** | 长期迭代导致技能文件充斥着内联代码块、修复笔记、重复规则 |
| 🔄 **多处重复决策树** | 同一"规则表"或"决策逻辑"出现在多个章节中 |
| 🧩 **内联代码过多** | 大量实现代码直接嵌入 SKILL.md，应移至 `scripts/` |
| 🏛️ **需要达到发布标准** | 重构后的技能可以提交到 SkillHub 公开发布 |
| 🤖 **用户明确要求标准化** | 收到"按规范整理"、"标准化"、"提炼成 skill"等指令时 |

### 何时不用

| 场景 | 原因 |
|------|------|
| 🆕 **新建技能（绿场）** | 请直接使用 `hermes-agent-skill-authoring` 从头编写 |
| ✅ **技能已在规范内** | SKILL.md 8–15k、references/ 已拆分、验证通过 |
| 📚 **故意密集的技能** | 安全/合规类技能有特殊需求，不适合强行拆分 |

---

## 🔄 工作流概览

本技能遵循 **7 步工作流**，每一步都有明确的输入和输出：

```mermaid
flowchart LR
    A[1️⃣ 调查] --> B[2️⃣ 加载规范]
    B --> C[3️⃣ 规划拆分]
    C --> D[4️⃣ 写新 SKILL.md]
    D --> E[5️⃣ 写 references/]
    E --> F[6️⃣ 验证]
    F --> G[7️⃣ 发布]
```

### 步骤详情

| 步骤 | 操作 | 产出 |
|------|------|------|
| **1. 调查** | 完整阅读原 SKILL.md，标记超长章节、内联代码、重复内容 | 问题清单 + 统计报告 |
| **2. 加载规范** | `skill_view name=hermes-agent-skill-authoring` 加载最新规范 | 格式约束清单 |
| **3. 规划拆分** | 确定 3–5 个最大的独立主题，规划哪些移入 references/ | 拆分方案表 |
| **4. 写新 SKILL.md** | 按模板编写 8–15k 的精炼 SKILL.md | 新 SKILL.md |
| **5. 写 references/** | 为每个因子化主题编写 2–9k 的引用文件 | 多个 `references/*.md` |
| **6. 验证** | `python scripts/validate_skill.py` 运行全套检查 | 验证报告 |
| **7. 发布** | 版本提升 → 添加 Changelog → 可选发布到 SkillHub | 新版本 Release |

### 因子化模式速查

| 原始内容 | 目标位置 | 示例 |
|---------|---------|------|
| 内联 CSS 修复代码 | `references/css-fixes.md` | 提取完整 CSS，SKILL.md 保留摘要表 |
| 多层规则/降噪逻辑 | `references/noise-stripper.md` | 保留 3 级×12 规则表 |
| 调试/测试模式 | `references/injection-testing.md` | 4 种表单夹具 + 正则模式 |
| 实现代码 (>50 行) | `scripts/<name>.py` | 独立可运行脚本 |
| API 代码表/组件表 | `references/<topic>.md` | H5 组件映射表 |
| 简短介绍/快速开始 | 保留在 SKILL.md 中 | 合并为一个"快速开始"章节 |

---

## 🧪 验证脚本

仓库内置 `scripts/validate_skill.py`，这是一个零外部依赖（仅 stdlib）、运行时间 <100ms 的验证工具。

```bash
# 验证指定 SKILL.md
python scripts/validate_skill.py ~/.hermes/skills/my-skill/SKILL.md

# 自动检测当前目录下的 SKILL.md
python scripts/validate_skill.py .
```

### 检查项

| 检查项 | 说明 | 失败处理 |
|--------|------|---------|
| ✅ Frontmatter 格式 | 以 `---` 开头，`\n---\n` 结尾 | 输出具体行号 |
| ✅ 必需字段 | `name`, `description`, `version`, `author`, `license`, `metadata` | 列出缺失字段 |
| ✅ name 规范 | 1–64 字符，仅小写字母、连字符、数字 | 标出违规字符 |
| ✅ description | 1–1024 字符，应以 "Use when ..." 开头 | 提示长度上限 |
| ✅ 文件大小 | 8,000–15,000 字符（同行标准） | 超出则 warning |
| ✅ 必需章节 | `## When to Use`, `## Common Pitfalls`, `## Verification Checklist` | 列出缺失章节 |
| ✅ 引用完整性 | 所有 `references/*.md` 链接指向真实文件 | 列出缺失文件 |

---

## 🏗️ 仓库结构

```
refactor-skill-to-spec/
├── SKILL.md                  # 技能主文件（本技能自身即按规范重构）
├── _meta.json                # Hermes 元数据（slug、版本、发布信息）
├── scripts/
│   └── validate_skill.py    # 验证脚本（stdlib-only, <100ms）
└── README.md                 # 本文件 — 项目中文说明文档
```

---

## 🔗 相关链接 & 资源

| 资源 | 链接 |
|------|------|
| 📖 Hermes Agent 文档 | [https://hermes-agent.nousresearch.com/docs](https://hermes-agent.nousresearch.com/docs) |
| 📦 Hermes 技能编写规范 | `skill_view name=hermes-agent-skill-authoring` |
| 📂 GitHub 仓库 | [yunxiafei/refactor-skill-to-spec](https://github.com/yunxiafei/refactor-skill-to-spec) |
| 📮 SkillHub 发布技能 | [publish-skill-to-skillhub](https://hermes-agent.nousresearch.com/docs/skills/publish-skill-to-skillhub) |
| 🐍 Python 3.8+ | [python.org](https://www.python.org/) |

### 相关技能

- **`hermes-agent-skill-authoring`** — Hermes 技能编写标准规范，重构流程的核心参考
- **`publish-skill-to-skillhub`** — 重构完成后发布到 SkillHub 的完整工作流

---

## 📜 许可证

[MIT License](SKILL.md) — 自由使用、修改和分发。

---

## 🙏 致谢

本技能遵循 [Anthropic Agent Skills 开放标准 (2025-12-18)](https://hermes-agent.nousresearch.com/docs) 设计，旨在推动 Hermes 生态中技能的规范化与高质量标准。

---

> 💡 **提示**：重构后记得运行 `python scripts/validate_skill.py <your-SKILL.md>` 确保一切合规！
