# IxDF Event Promo

[中文](#中文) | [English](#english)

## 中文

这是为 **IxDF Local Leaders（地方小组负责人）** 设计的 Codex 技能。提供活动链接，就能为你的小组准备 LinkedIn 英文文案和品牌海报，也可以将资料归档到 Obsidian。

### 先确认主办小组

每次开始为新活动做宣传时，Codex 都会先问你一个问题。

> 这场活动由哪个 IxDF 地方小组主办？请告诉我城市、地区或小组全名。

你可以回答“London”或“IxDF London”。如果你已经在请求中写明了小组，Codex 会直接向你确认。等你回复后，它才会打开活动链接并开始制作。

例如，IxDF London 主办一场线上活动时，文案和海报会把 **IxDF London** 写在主办方的位置，活动地点则按活动页面标注为线上。修改同一场活动的文案时，无需重复回答。

### 在 Codex 中使用

安装技能后，可以这样开始。

```text
请用 $ixdf-event-promo 为这场活动写一篇 LinkedIn 英文帖文，
制作一张品牌海报，并将两者归档到我的 Obsidian。

[粘贴 IxDF 活动链接]
```

如果只需要文案，直接说明即可。默认使用英式英语。

### 你会得到什么

- **LinkedIn 文案**。根据活动页面核对日期、起止时间、时区、地点或线上平台、费用及会员要求，保留完整报名链接。
- **品牌海报**。使用小组提供的 IxDF 原版标志和品牌规范，检查排版与活动信息后，交付 PNG 和可编辑的 SVG 源文件。
- **Obsidian 笔记（可选）**。每场活动一篇笔记，记录主办小组、活动链接、文案、图片和发布状态。

默认只生成草稿。只有负责人明确要求时，才会执行发布或定时发布。归档草稿不代表活动帖文已经发布。

### 使用前准备

Codex 需要能访问活动页面。制作海报时，请提供小组的品牌规范、原版标志和可用的设计模板。技能会遵循当前项目的文件整理规则。

如需归档，请指定 Obsidian 知识库，并准备 Python 3。脚本只使用标准库。品牌素材和知识库由各小组自行管理，不随仓库提供。

### 仓库文件

| 文件 | 用途 |
| --- | --- |
| [SKILL.md](SKILL.md) | 主办小组确认流程、制作要求和归档清单示例 |
| [agents/openai.yaml](agents/openai.yaml) | Codex 中的技能名称、简介和建议提示词 |
| [scripts/archive_event.py](scripts/archive_event.py) | 将准备好的活动资料写入 Obsidian |

### 手动归档

参照 [SKILL.md](SKILL.md) 准备 JSON 清单，与文案和海报放在一起。将 `local_group` 填为已确认的小组全名，例如 `IxDF London`，并用同一名称作为 `note_name` 的开头。旧清单需要补充 `local_group`。缺少小组名称时，脚本会停止，不会写入文件。

在仓库根目录运行以下命令，先写入临时文件夹。

```bash
python3 scripts/archive_event.py /path/to/manifest.json --vault /path/to/staging-vault
```

检查笔记和附件后，将临时路径换成实际知识库路径再运行。笔记保存在知识库根目录，附件保存在 `Attachments/<local_group> - YYYY-MM-DD/`。重复运行时，内容相同的文件会保留。如果已有文件内容不同，脚本会在写入前停止。

## English

**IxDF Event Promo** is a Codex skill for **IxDF Local Leaders**. Share a meetup link to prepare a LinkedIn caption and a branded poster for your group. You can also archive both in Obsidian.

### Confirm the organising group first

Codex begins each new event promotion with one question.

> Which IxDF Local Group is organising this event? Please share the city, region or full group name.

You can reply with “London” or “IxDF London”. If you have already named the group, Codex asks you to confirm it. It waits for your reply before opening the link or preparing any materials.

For example, when IxDF London hosts an online meetup, the caption and poster credit **IxDF London** as the organiser and show the online venue listed on the event page. You only need to confirm the group once per event.

### Use in Codex

Once the skill is installed, try this prompt.

```text
Use $ixdf-event-promo to write a LinkedIn caption and create a branded
poster for this meetup. Archive both in my Obsidian vault.

[Paste the IxDF meetup link here]
```

You can also ask for just the caption. The skill uses British English by default.

### What you get

- **LinkedIn caption.** Codex checks the date, start and end times, time zone, venue or platform, price and membership requirements against the event page and keeps the registration link intact.
- **Branded poster.** Codex uses your group’s original IxDF logo and brand guidelines, then checks the layout and event details before delivering a PNG and an editable SVG.
- **Optional Obsidian note.** Each event gets one note with the organising group, source link, caption, artwork and publication status.

The skill prepares drafts by default. Publishing or scheduling a post requires an explicit request from the Local Leader. Archiving a draft does not mark it as published.

### Before you start

Codex needs access to the event page. For a poster, provide your group’s brand guidelines, original logo and any available design templates. The skill follows the filing conventions of the current project.

For archiving, specify your Obsidian vault and have Python 3 available. The helper uses only the standard library. Each group manages its own brand assets and vault separately from this repository.

### Repository contents

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | Group confirmation, production instructions and an example archive manifest |
| [agents/openai.yaml](agents/openai.yaml) | Codex display name, description and suggested prompt |
| [scripts/archive_event.py](scripts/archive_event.py) | Saves prepared event materials to Obsidian |

### Manual archiving

Use the example in [SKILL.md](SKILL.md) to prepare a JSON manifest beside the caption and poster. Set `local_group` to the confirmed full name, such as `IxDF London`, and start `note_name` with the same name. Add `local_group` to older manifests. If the group is missing, the helper stops before writing any files.

Run the following command from the repository root using a staging folder first.

```bash
python3 scripts/archive_event.py /path/to/manifest.json --vault /path/to/staging-vault
```

Inspect the note and attachments, then run the command again with your vault path. Notes go at the vault root and assets go under `Attachments/<local_group> - YYYY-MM-DD/`. Identical repeats are safe. If an existing file differs, the helper stops before writing.
