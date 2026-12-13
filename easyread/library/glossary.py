"""Validation shared by saved papers and incoming translation batches."""


def valid_entries(value) -> list[dict]:
    if not isinstance(value, list):
        return []
    return [entry for entry in value if isinstance(entry, dict)
            and all(isinstance(entry.get(key), str) and entry[key].strip() for key in ("en", "zh"))]


def merge_glossary(paper: dict, incoming) -> None:
    if "glossary" not in paper and not incoming:
        return
    have = set()
    glossary = []
    for entry in valid_entries(paper.get("glossary")) + valid_entries(incoming):
        key = " ".join(entry["en"].casefold().split())
        if key not in have:
            glossary.append(entry)
            have.add(key)
    paper["glossary"] = glossary


def save(ws, body: dict) -> dict:
    """Save the preferred term and update only context-matched translator text."""
    from ..app.i18n import tr
    from ..translate import terms

    source, target = body.get("en"), body.get("zh")
    if any(not isinstance(value, str) or not value.strip() or len(value) > 240 or "\n" in value
           for value in (source, target)):
        raise ValueError(tr("请输入有效的原术语和译法"))
    source, target = source.strip(), target.strip()

    def apply(paper):
        entries = valid_entries(paper.get("glossary"))
        key = " ".join(source.casefold().split())
        row = next((entry for entry in entries if " ".join(entry["en"].casefold().split()) == key), None)
        if row is None:
            entries.append({"en": source, "zh": target})
        elif row["zh"] != target:
            previous = dict(row)
            row["zh"] = target
            terms.unify(entries, {"blocks": paper.get("blocks", []), "glossary": [previous]})
        paper.setdefault("preferred_terms", {})[key] = target
        paper["glossary"] = entries
        return {"glossary": entries}

    return ws.update("paper", apply)
