---
name: ixdf-event-promo
description: Help IxDF Local Leaders promote a meetup. Ask which IxDF Local Group is organising it before preparing a LinkedIn caption, a branded poster or an Obsidian archive from an event link.
---

# IxDF event promotion

## Ask about the Local Group first

For each new promotion, ask this question in the leader’s language as your first reply and wait for the answer before opening the link, drafting copy, making artwork or writing files.

- English — “Which IxDF Local Group is organising this event? Please share the city, region or full group name.”
- 中文 — “这场活动由哪个 IxDF 地方小组主办？请告诉我城市、地区或小组全名。”

If the leader has already named a group in the request, confirm it directly, for example “Is IxDF London the organising group for this event?” A reply with just a city or region is enough. Add the `IxDF` prefix once and preserve the local spelling. If the name is ambiguous, clarify it with the leader.

Use the confirmed name throughout this event, including follow-up revisions. Never infer a group from an earlier event, a venue, a time zone, a file path or the examples below. The organising group and event location can differ, especially for online meetups.

## Prepare the requested materials

1. **Verify the event.** Read the supplied meetup page. If no link was supplied, ask for it after confirming the group. Check the organiser, title, date, start and end times, time zone, venue or platform, price and membership requirements. Resolve any mismatch with the leader. Preserve the registration URL exactly, including query parameters.
2. **Use the group’s resources.** Follow the active workspace’s instructions, production rules and filing conventions. Use the group’s supplied brand guidelines, original IxDF logo and editable templates where available. Ask for any essential missing asset before finalising branded artwork. Keep drafts in an event folder in the current workspace if no other location is specified.
3. **Draft the caption.** Write concise British English by default, using the confirmed group’s name and voice. Open with something specific about the event, explain what participants will do, then give the practical details and registration link. Keep private meeting credentials out of public copy. Never invent speakers, agendas, prices or claims.
4. **Create the poster.** Show the confirmed group name separately from the venue or online platform. Choose a suitable visual, reusing artwork or generating an illustration if useful. Typeset the text and place the original logo separately. Check facts, legibility, clipping, contrast and logo clear space in the rendered poster. Save the PNG, self-contained SVG and any new art or prompt alongside the UTF-8 caption.
5. **Archive and deliver.** Use the helper below when the leader has configured or requested an Obsidian archive. Confirm the vault path if it is unclear and read its applicable `AGENTS.md` before writing. Verify each attachment and return the poster preview and links to the files and note actually created.

Respect a narrower request, such as a caption only. Prepare drafts by default. Posting, scheduling or sending to LinkedIn requires an explicit request from the Local Leader. Keep archived drafts distinct from verified publications.

## Archive helper

Save a JSON manifest beside the deliverables. Use the confirmed full group name for `local_group` and at the start of `note_name`. Use the actual event title, dates, registration URL and relative filenames. The following fictional example illustrates the format only.

```json
{
  "local_group": "IxDF London",
  "created": "2026-10-29",
  "event_date": "2026-11-06",
  "title": "Designing for Everyday Journeys",
  "note_name": "IxDF London - 2026-11-06 - Designing for Everyday Journeys",
  "source_url": "https://ixdf.org/meetups/example",
  "status": "draft",
  "caption_file": "linkedin-caption.txt",
  "assets": [
    {"file": "poster.png", "label": "Poster", "embed": true},
    {"file": "poster.svg", "label": "Editable source", "embed": false}
  ]
}
```

Use `notice` for uncertainty about publication and `published_url` for a confirmed post. Each asset can specify a safe destination filename with `name`.

Run `python3 scripts/archive_event.py MANIFEST.json --vault VAULT_PATH` from the skill directory. Try a staging folder first and inspect the note and links before using the intended vault. The helper saves one note at the vault root and assets under `Attachments/<local_group> - YYYY-MM-DD/`. Identical repeats are safe. If existing files differ, inspect the conflict and preserve the leader’s edits.
