#!/usr/bin/env python3
"""Archive one event's verified caption and assets into an Obsidian vault."""
import argparse
import datetime
import json
from pathlib import Path


def safe_name(value):
    if not isinstance(value, str) or not value or value in (".", ".."):
        raise ValueError("Invalid empty filename")
    if any(c in value for c in '/\\\n\r\0[]|'):
        raise ValueError(f"Unsafe filename: {value!r}")
    return value


def archive(manifest_path, vault):
    manifest_path = manifest_path.resolve()
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    group = data.get("local_group")
    if not isinstance(group, str) or not group.strip():
        raise ValueError("Missing local_group. Confirm the organising IxDF Local Group first.")
    group = safe_name(group.strip())
    if not group.startswith("IxDF ") or not group[5:].strip():
        raise ValueError("Use the full local_group name, including the IxDF prefix.")
    for key in ("created", "event_date"):
        datetime.date.fromisoformat(data[key])
    for key in ("title", "source_url", "status", "caption_file", "note_name"):
        if not data.get(key):
            raise ValueError(f"Missing {key}")
    if not data["source_url"].startswith("https://"):
        raise ValueError("Event source must be an https URL")
    source = manifest_path.parent
    caption = (source / data["caption_file"]).read_text(encoding="utf-8").strip()
    if not caption:
        raise ValueError("Caption is empty")
    note_name = safe_name(data["note_name"]) + ".md"
    attachment_dir = Path("Attachments") / f"{group} - {data['event_date']}"
    files = {}
    body = [f"# {data['title']}", "", f"{group} · [Event page]({data['source_url']}) · [[References/IxDF]]", ""]
    if data.get("published_url"):
        body += [f"[Published LinkedIn post]({data['published_url']})", ""]
    if data.get("notice"):
        body += [f"> {data['notice']}", ""]
    for item in data["assets"]:
        asset_file = source / item["file"]
        content = asset_file.read_bytes()
        if not content:
            raise ValueError(f"Empty asset: {asset_file}")
        target = attachment_dir / safe_name(item.get("name", asset_file.name))
        if target in files:
            raise ValueError(f"Duplicate asset destination: {target}")
        files[target] = content
        label = item.get("label", "Attachment")
        if item.get("embed"):
            body += [f"## {label}", "", f"![[{target.as_posix()}]]", ""]
        else:
            body += [f"[[{target.as_posix()}|{label}]]", ""]
    body += ["## LinkedIn", "", caption, ""]
    properties = {
        "created": data["created"],
        "event_date": data["event_date"],
        "local_group": group,
        "status": data["status"],
        "channel": "LinkedIn",
        "community": "[[References/IxDF]]",
        "source": data["source_url"],
    }
    front = "---\n" + "\n".join(
        f"{key}: {json.dumps(value, ensure_ascii=False)}" for key, value in properties.items()
    ) + "\n---\n"
    files[Path(note_name)] = (front + "\n".join(body)).encode("utf-8")
    # Preflight every collision before writing anything; preserve user edits.
    for rel, content in files.items():
        destination = vault / rel
        if destination.exists() and destination.read_bytes() != content:
            raise FileExistsError(f"Existing content differs; left unchanged: {destination}")
    written = []
    for rel, content in files.items():
        destination = vault / rel
        if not destination.exists():
            destination.parent.mkdir(parents=True, exist_ok=True)
            with destination.open("xb") as handle:
                handle.write(content)
            written.append(str(destination))
        if destination.read_bytes() != content:
            raise OSError(f"Verification failed: {destination}")
    return {"note": str(vault / note_name), "created_files": written,
            "verified_files": len(files)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--vault", required=True, type=Path)
    args = parser.parse_args()
    print(json.dumps(archive(args.manifest, args.vault), ensure_ascii=False, indent=2))
