---
name: ixdf-event-promo
description: Turn a Kathy-provided IxDF meetup link into a British-English LinkedIn caption and branded poster, then archive both in her Obsidian vault. Use for IxDF event promotion and the agreed link-to-poster workflow.
---

# IxDF event promotion

Kathy's agreed trigger is an IxDF meetup link sent for promotion: verify the event, produce the English caption and poster, and archive them in Obsidian. This is an on-demand Codex workflow; it does not schedule monitoring or publish posts.

## Project and defaults

- Project: `/Users/kanqianqian/Library/Mobile Documents/com~apple~CloudDocs/IxDF`.
- Read `IxDF-Media-Resources/IxDF-AI协作规则.md` there. It is the single source for durable production rules; avoid duplicating it.
- Obsidian vault: `/Users/kanqianqian/Library/Mobile Documents/iCloud~md~obsidian/Documents/Elegant-at-any-age`. Read its `AGENTS.md` before writes. Event notes belong at the root, media under `Attachments/IxDF Shanghai - YYYY-MM-DD/`.
- Prior visual example and editable builder: `output/ixdf-shanghai-learning-life-linkedin/`. Its 1080 × 1350 charcoal layout, lime title accent and lavender information panel are a starting point, not a restriction on future explicit requests.
- Use the original IxDF logo from the project's media folder. Apply its guideline PDF for clear space, proportions and contrast.
- Current request overrides defaults, including requests for text only.

## Make the deliverables

1. Read the supplied event page. Verify its title, date, start/end time, timezone, location/platform, price and membership requirements before printing those details. Preserve the supplied registration URL. Ask only for missing facts that prevent a finished result.
2. Write a concise British-English caption in IxDF Shanghai's community voice: a concrete opening, what people will discuss or do, a welcoming close, then date/time/location/registration. Do not invent speakers, claims or agendas. Leave Zoom credentials and unrelated personal details out of public copy.
3. Adapt the editable poster layout and choose a relevant visual. Use the imagegen skill and built-in image tool when a new raster illustration helps; typeset text and place the original logo separately for accuracy. Reusing suitable existing artwork is fine. Save PNG, self-contained SVG and any new art/prompt under a descriptive event folder in `output/`.
4. Render and inspect the final poster for text accuracy, readable hierarchy, clipping and logo clear space. Check it against the event facts. Save the final caption as UTF-8 text.
5. Archive the final images and caption using the helper below. Keep one event per note, include the source link, status and appropriate `[[References/IxDF]]` link. Preserve user edits. Never overwrite a conflicting note: inspect and make a deliberate revision or a new version.
6. Verify saved files and every embedded image path. Return the poster preview and links to the actual Obsidian note and PNG.

Only draft by default. Do not post, schedule or send to LinkedIn unless Kathy explicitly requests that action. If a published reference cannot be read, distinguish the archived draft from the published version.

## Archive helper

`scripts/archive_event.py MANIFEST.json --vault VAULT_PATH` copies assets and creates the note. Run it first against a staging folder when preparing an external write; it refuses conflicting existing content. Identical repeats are safe.

The manifest lives beside the event deliverables. Paths below are relative to its folder. Use the actual source filename and a descriptive safe destination name.

```json
{
  "created": "2026-10-29",
  "event_date": "2026-11-06",
  "title": "IxDF Shanghai: Learning, Life & Finding Our Own Way",
  "note_name": "IxDF Shanghai - 2026-11-06 - Learning, Life & Finding Our Own Way",
  "source_url": "https://ixdf.org/meetups/...",
  "status": "draft",
  "caption_file": "linkedin-caption.txt",
  "assets": [
    {"file": "poster.png", "name": "poster.png", "label": "海报", "embed": true},
    {"file": "poster.svg", "name": "poster.svg", "label": "可编辑源文件", "embed": false}
  ]
}
```

Optional `notice` records uncertainty about a published version; optional `published_url` links a confirmed user-published post. The helper is deterministic archival only: Codex still verifies facts, creates content and visually reviews the poster.
