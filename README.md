# IxDF Event Promo

[English](#english) | [中文](#中文)

## English

**One IxDF meetup link, a poster and a banner.** This Codex skill helps IxDF Local Leaders create a portrait poster for LinkedIn and a wide banner for the IxDF event page.

[Download the annotatable README (HTML)](https://github.com/KathyKan9/ixdf-event-promo/releases/download/readme-review/ixdf-event-promo-readme-review.html) and open it in a browser to leave notes on selected text.

### How to use it

Paste the meetup link into Codex with a prompt like this one.

```text
Use $ixdf-event-promo to create a poster and banner for this event.
[Paste the IxDF meetup link here]
```

Codex opens the meetup page and uses the IxDF Local Group listed under **Presented by**. It also checks the title, date, time, time zone and venue or online format. If essential details are still missing or conflicting, Codex asks for the relevant information or a screenshot. Revisions to the same event use the group already identified.

### You receive two PNG images

| Image | Default size | Design |
| --- | --- | --- |
| LinkedIn poster | 1080 × 1350 px (4:5) | A portrait layout with a clear title, main visual, host group and practical details that are easy to read on a phone. |
| IxDF website banner | 1920 × 720 px (8:3) | A wide layout with the title, group name and illustration clear of the cropping edges. The event page handles registration. |

The two images share a visual theme, with a composition designed for each format. For a coffee meetup, the poster might place a coffee pot below the title and the time and venue at the bottom. The banner could place the title on the left and the illustration on the right.

Provide your group’s original IxDF logo and brand guidelines or keep them in the current project. You can include a template or specify different dimensions with your link. Codex checks the exported images and returns previews and file links. You can also request just one format.

### Skill files

- [SKILL.md](SKILL.md) covers reading the event page, identifying the Local Group, design and export checks.
- [agents/openai.yaml](agents/openai.yaml) defines the Codex display name, description and suggested prompt.

## 中文

**一个 IxDF 活动链接，Poster + Banner。** 这款 Codex 技能帮助 IxDF Local Leaders（地方小组负责人）制作 LinkedIn 竖版海报和 IxDF 活动页横幅。

下载[圣诞树批注版 README（HTML）](https://github.com/KathyKan9/ixdf-event-promo/releases/download/readme-review/ixdf-event-promo-readme-review.html)，在浏览器中打开即可选字批注。

### 如何使用

在 Codex 中粘贴活动链接，并输入以下提示词。

```text
请用 $ixdf-event-promo 为这场活动制作海报和横幅。
[粘贴 IxDF 活动链接]
```

Codex 会打开活动页，读取 **Presented by** 栏里的 IxDF 主办小组，并核对标题、日期、时间、时区和地点或线上形式。只有影响成品的信息仍然缺失或有冲突时，才会请你补充相关资料或截图。修改同一场活动的图片时，会沿用已识别的小组。

### 你会收到两张 PNG 图片

| 图片 | 默认尺寸 | 画面重点 |
| --- | --- | --- |
| LinkedIn 竖版海报 | 1080 × 1350 像素（4:5） | 突出主题、主视觉、主办小组和参加活动所需的信息，方便在手机上阅读。 |
| IxDF 官网横幅 | 1920 × 720 像素（8:3） | 为宽屏重新编排标题、小组名称和插画，给页面裁切留出空间。报名由活动页承接。 |

两张图共用同一套视觉元素，分别排版。比如一场咖啡交流会，竖版海报可以把咖啡壶插画放在标题下方，底部列出时间和地点。横幅则可以把标题放在左侧，插画移到右侧。

请提供小组使用的 IxDF 原版标志和品牌规范，或将它们放在当前项目中。如果已有模板或指定尺寸，可以随链接一并提供。技能会检查导出的图片，并返回预览和文件链接。只需要其中一张时，直接说明即可。

### 技能文件

- [SKILL.md](SKILL.md) 说明如何读取活动页、识别主办小组、设计两种版式并检查导出文件。
- [agents/openai.yaml](agents/openai.yaml) 定义 Codex 中的显示名称、简介和建议提示词。
