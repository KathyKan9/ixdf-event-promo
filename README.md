# IxDF Event Promo

[English](#english) · [中文](#中文)

## English

**Input** · IxDF meetup link + reference image  
**Output** · Social media poster + IxDF event banner (PNG)

I made this skill for [IxDF](https://ixdf.org/why-learn-design-with-ixdf?r=qianqian-kan "My IxDF membership referral link") Local Leaders organising meetups with limited time or a small budget. It handles image sizes, logo placement and the layout of the date, time and venue. **You choose the idea, the words and the visual style.**

### Installation

Send this to an AI agent that supports skills and can create images.

```text
Install the skill from https://github.com/KathyKan9/ixdf-event-promo
```

Your agent reads the design rules in [SKILL.md](https://github.com/KathyKan9/ixdf-event-promo/blob/main/SKILL.md). You only need to share your group’s original IxDF logo and brand guidelines if they’re missing from the project.

### Usage

Send the meetup link and reference image together. Here’s how a conversation with your agent might go.

- “Make a poster for this meetup using the attached image as a reference.”
- “Keep the time and venue on the poster. Just make them easier to see.”
- “Now make a banner for the IxDF event page.”

### How it works

- The agent reads **Presented by** on the meetup page to identify your Local Group. It checks the event details and asks only about missing or conflicting information.
- It adapts the same visual idea to **two layouts**. You can share a template, specify a size or request just one image.
- Review the drafts and say **what to keep and what to change**. The agent checks the PNGs and returns previews and file links.

| PNG | Default size |
| --- | --- |
| Social media poster | 1080 × 1350 px (4:5) |
| IxDF event banner | 1920 × 720 px (8:3) |

### Examples

| Poster draft | IxDF banner draft |
| --- | --- |
| ![An early poster with the moka pot and a joining instruction, but no time or venue.](examples/coffee-poster-draft.webp) | ![The wide banner places the event details on the left and the same illustration on the right.](examples/coffee-banner-draft.png) |


### Related skill

[IxDF LinkedIn Copy](https://github.com/KathyKan9/ixdf-linkedin-copy) helps you write invitations and recaps. Event Promo handles the artwork.

## 中文

**输入** · IxDF 活动链接 + 参考图  
**输出** · 社交媒体海报 + IxDF 活动页横幅（PNG）

这款技能适合时间或预算有限的 [IxDF](https://ixdf.org/why-learn-design-with-ixdf?r=qianqian-kan "我的 IxDF 会员推荐链接") Local Leaders（地方小组负责人）。它会按规范设置图片尺寸、摆放 Logo，排好日期、时间和地点。**活动想传达什么、用什么图、怎么说，都由你来定。**

### 安装

选一个支持安装技能、能制作图片的 AI Agent，把这句话发给它。

```text
请帮我安装这个技能 https://github.com/KathyKan9/ixdf-event-promo
```

安装后，Agent 会读取 [SKILL.md](https://github.com/KathyKan9/ixdf-event-promo/blob/main/SKILL.md) 里的制图规则。如果项目里还没有小组用的 IxDF 原版 Logo 和品牌规范，一并发给它。

### 使用

把活动链接和参考图一起发给 Agent。你可以像这样分几次说。

- “参考这张图，帮我做一张这场活动的海报。”
- “时间和地点还是要保留的，只是想让它们更清楚一些。”
- “再做一张放在 IxDF 活动页上的横幅。”

### 它怎么做

- Agent 从活动页的 **Presented by** 读取主办小组，核对活动信息。只有关键信息缺失或冲突时才会询问。
- 海报和横幅沿用同一个创意，**竖版和横版分别排版**。你可以提供模板、指定尺寸，也可以只做一张。
- 看过草稿后，告诉 Agent **哪些要保留、哪些要改**。它会检查导出的 PNG，附上预览和文件链接。

| PNG 图片 | 默认尺寸 |
| --- | --- |
| 社交媒体竖版海报 | 1080 × 1350 像素（4:5） |
| IxDF 活动页横幅 | 1920 × 720 像素（8:3） |

### 案例 


| 竖版海报草稿 | IxDF 活动页横幅草稿 |
| --- | --- |
| ![海报上有摩卡壶和入群提示，却找不到时间和地点。](examples/coffee-poster-draft.webp) | ![横幅左侧是活动信息，右侧是同一幅摩卡壶插画。](examples/coffee-banner-draft.png) |

 
### 搭配使用

Event Promo 负责做图。写活动邀请或回顾时，可以用 [IxDF LinkedIn Copy](https://github.com/KathyKan9/ixdf-linkedin-copy)。
