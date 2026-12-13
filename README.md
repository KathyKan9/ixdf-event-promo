# IxDF Event Promo

[中文](#中文) | [English](#english)

## 中文

一个个人 Codex 技能：将 IxDF 活动链接转化为英式英语 LinkedIn 文案与品牌海报，并整理归档至 Obsidian。

为 Kathy 的 IxDF Shanghai 活动宣传工作流而设计。

### 能做什么

1. **核实活动信息。** 根据提供的活动页面，核实标题、日期、时间、时区、地点或线上平台、费用及会员要求。
2. **制作宣传内容。** 撰写简洁的 LinkedIn 文案，并使用原版 IxDF Logo 和本地品牌规范制作海报。
3. **检查交付文件。** 检查信息准确性、字体排版、版式与 Logo 位置，再保存文案、PNG 海报及自包含的 SVG 源文件。
4. **归档活动资料。** 创建包含文案、图片、来源链接及状态的 Obsidian 笔记，同时保留用户已有的修改。

### 在 Codex 中使用

安装技能后，提供活动链接并输入类似请求：

```text
使用 $ixdf-event-promo，为这个 IxDF 活动制作英式英语 LinkedIn 文案
和品牌海报，并归档到我的 Obsidian：

[在这里粘贴活动链接]
```

也可以缩小交付范围，例如只生成文案。当前请求优先于技能的默认设置。

### 本地环境

本技能目前使用 Kathy 本地 IxDF 工作区和 Obsidian 知识库的配置。使用前，尤其是换到另一台电脑时，请对照当前项目指南检查 [SKILL.md](SKILL.md) 中的路径。

工作流需要：

- 能访问活动页面的 Codex，以及制作、检查海报所需的工具。
- 本地 IxDF 制作规则、原版 Logo、品牌规范及可编辑版式参考。
- 可访问的 Obsidian 知识库，以及适用的 `AGENTS.md` 指令。
- Python 3，用于运行归档脚本；脚本仅使用 Python 标准库。

项目素材和 Obsidian 知识库单独维护，不包含在本仓库内。

### 仓库文件

| 文件 | 用途 |
| --- | --- |
| [SKILL.md](SKILL.md) | 工作流、本地路径、制作要求及归档清单示例。 |
| [agents/openai.yaml](agents/openai.yaml) | Codex 中的显示名称、技能简介及建议提示词。 |
| [scripts/archive_event.py](scripts/archive_event.py) | 复制准备好的素材，并创建 Obsidian 活动笔记。 |

### 归档脚本

参照 [SKILL.md](SKILL.md) 中的示例准备 JSON 清单，并将它与活动交付文件放在一起。清单中的源文件路径相对于清单所在文件夹。

从仓库根目录运行，先使用临时知识库：

```bash
python3 scripts/archive_event.py /path/to/manifest.json --vault /path/to/staging-vault
```

检查生成的笔记和附件，再将命令中的知识库路径替换为实际目标路径并运行。笔记保存在知识库根目录，素材保存在 `Attachments/IxDF Shanghai - YYYY-MM-DD/`。

脚本会在写入前检查已有内容是否冲突；若文件内容不同，会停止写入并保留原文件。内容完全相同时可以安全重复运行。脚本负责归档已准备好的文件，活动核实、文案撰写及视觉检查由 Codex 工作流完成。

### 发布状态

工作流默认生成草稿，不会自动发帖、安排定时发布或监控活动。发布需要 Kathy 明确提出请求；已归档草稿与已核实的发布版本会保持区分。

## English

A personal Codex skill for turning an IxDF meetup link into British-English LinkedIn copy, a branded poster and an organised Obsidian archive.

Built for Kathy's IxDF Shanghai event-promotion workflow.

### What it does

1. **Checks the event details.** Verifies the title, date, time, timezone, venue or platform, price and membership requirements against the supplied event page.
2. **Prepares the promotion.** Writes a concise LinkedIn caption and creates poster artwork using the original IxDF logo and local brand guidelines.
3. **Reviews the deliverables.** Checks factual accuracy, typography, layout and logo placement, then saves the caption, PNG poster and self-contained SVG source.
4. **Archives the result.** Creates an Obsidian note containing the caption, artwork, source link and status, while preserving existing user edits.

### Use in Codex

With the skill installed, send an event link and a request such as:

```text
Use $ixdf-event-promo to prepare a British-English LinkedIn caption
and branded poster for this IxDF meetup, then archive them in my Obsidian vault:

[paste the event link here]
```

You can also request a narrower deliverable, such as a caption only. The current request takes precedence over the skill's defaults.

### Local setup

The skill is currently configured for Kathy's local IxDF workspace and Obsidian vault. Review the paths in [SKILL.md](SKILL.md) against the current project guide before using it, particularly on another machine.

The workflow needs:

- Codex with access to the event page and the tools required to create and inspect poster artwork.
- Local IxDF production rules, original logo, brand guidelines and editable layout references.
- An accessible Obsidian vault and its applicable `AGENTS.md` instructions.
- Python 3 for the archive helper, which uses only the standard library.

The project assets and Obsidian vault are maintained separately and are not included in this repository.

### Repository contents

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | Workflow, local paths, production requirements and example archive manifest. |
| [agents/openai.yaml](agents/openai.yaml) | Codex display name, description and suggested prompt. |
| [scripts/archive_event.py](scripts/archive_event.py) | Copies prepared assets and creates the Obsidian event note. |

### Archive helper

Prepare a JSON manifest using the example in [SKILL.md](SKILL.md). Keep it beside the event deliverables; source file paths are relative to the manifest's folder.

Run from the repository root, using a staging vault first:

```bash
python3 scripts/archive_event.py /path/to/manifest.json --vault /path/to/staging-vault
```

Inspect the resulting note and attachments before running the same command with the intended vault path. Notes are saved at the vault root, and assets under `Attachments/IxDF Shanghai - YYYY-MM-DD/`.

The helper checks for conflicting existing content before writing and leaves differing files unchanged. Identical repeats are safe. It archives prepared files; event verification, copywriting and visual review are handled through the Codex workflow.

### Publication status

This workflow prepares drafts by default. It does not automatically publish posts, schedule content or monitor events. Publishing requires an explicit request from Kathy, and an archived draft is kept distinct from a verified published version.
