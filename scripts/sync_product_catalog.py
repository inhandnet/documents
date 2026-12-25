#!/usr/bin/env python3
"""Keep docs/product-catalog.json in sync with the docs/{en,zh} folder tree.

The Documents MCP indexer treats docs/product-catalog.json as the single
source of truth for product identity. Its real validation rule (see
inhand-docs-mcp's commit_builder.py / catalog.py) is:

  * "represented folders" are derived ONLY from folders that contain at
    least one Markdown file (`list_markdown_paths`, keyed by the top-level
    docs/{lang}/<folder> segment). A folder with no Markdown at all is
    never required to be registered.
  * PDF assets are resolved independently via `catalog.for_asset(folder,
    filename)`: if the folder itself is registered, the PDF belongs to that
    product; otherwise the PDF is matched by filename against every public
    product's id/aliases/display names. A folder that is nothing but PDFs
    (a pure spec-sheet/certificate aggregation folder, e.g. shared between
    several discontinued sub-models) is legitimately never listed in
    source_folders, and registering it would be a real regression: any PDF
    inside it that happens to filename-match a *different* registered
    product would then resolve to the wrong product, because the (now
    registered-but-wrong) folder short-circuits the filename fallback.
  * There is no requirement that a registered source_folder still exist on
    disk -- content can be "represented" purely through PDF filename
    matching even when the folder that originally held it has been
    renamed/removed. Disk existence of a registered folder is therefore not
    a meaningful signal for this script; it is deliberately NOT checked.

So this script only automates the one case that both requires action and is
mechanically safe:

  * A new top-level folder appears under docs/en/ and/or docs/zh/ AND
    contains at least one Markdown file -> a new catalog entry is appended
    automatically (kind "model", public, no aliases -- those still need a
    human).
  * A new top-level folder appears but contains no Markdown (pure PDF
    aggregation, etc.) -> silently skipped. It needs no catalog entry; MCP's
    own build validation will loudly fail if a PDF genuinely can't be
    resolved, which is a content problem for a human, not something this
    script can or should guess at.
  * A new folder's name is not ASCII (id cannot be safely derived) -> the
    script refuses to guess and exits non-zero so a human registers it.

It leaves existing catalog entries byte-for-byte untouched -- kind, public,
expected_languages and display_names are human-authored -- with exactly one
exception, "alias hand-off":

  * A sub-model with no documentation of its own (e.g. ISE2003D-P) is
    registered as an *alias* of the bare model (ISE2003D). Once the content
    team gives it its own Markdown folder, it must become an independent
    product -- and the alias MUST disappear in the same catalog change,
    because MCP's catalog loader puts ids, display names, aliases and source
    folders into one global lookup table and refuses to load the catalog at
    all on a duplicate ("duplicate lookup name ..."), which silently freezes
    every index update. So when a new folder's derived id normalizes to an
    existing entry's alias, that alias is removed from that entry and the new
    independent entry is registered in the same run.

Any *other* collision (an existing entry's id, one of its display_names, or
one of its source_folders) is never auto-resolved: the script reports it and
exits non-zero so a human decides.

New entries are spliced into the JSON text immediately before the closing of
the "products" array so that a diff only ever shows pure additions plus, at
most, the one-line alias removal -- no reformatting noise.

Design notes
------------
- Standard library only.
- Idempotent: running twice in a row produces zero further changes.

Usage
-----
    python scripts/sync_product_catalog.py            # write new entries
    python scripts/sync_product_catalog.py --check     # report only, exit
                                                        # non-zero if a write
                                                        # would be needed
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate_catalog_for_mcp as mcp_val

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = REPO_ROOT / "docs"
CATALOG_PATH = DOCS_DIR / "product-catalog.json"

LANGUAGES = ("en", "zh")

# Safety fuse: only auto-prune vanished source folders when count <= MAX_AUTO_PRUNE.
# Larger disappearances look like an accidental mass deletion and must fail loudly.
MAX_AUTO_PRUNE = 5

# Template/infrastructure directories under docs/{lang}/ that are not
# products. Kept in sync with scripts/validate_docs.py's EXCLUDED_DIRS.
EXCLUDED_DIRS = {"assets", "javascripts", "stylesheets"}

_PRODUCT_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")

TAIL = "\n  ]\n}\n"


class SyncError(Exception):
    """A situation the script deliberately refuses to auto-resolve."""


def discover_markdown_folders() -> dict[str, set[str]]:
    """Return {lang: {top-level folder names containing >=1 .md file}}.

    Mirrors the MCP indexer's own notion of "represented folder": only
    folders with Markdown content need a catalog entry. Pure-PDF folders are
    excluded here on purpose (see module docstring).
    """
    folders: dict[str, set[str]] = {}
    for lang in LANGUAGES:
        lang_root = DOCS_DIR / lang
        found = set()
        if lang_root.is_dir():
            for entry in lang_root.iterdir():
                if not entry.is_dir():
                    continue
                if entry.name.startswith("."):
                    continue
                if entry.name in EXCLUDED_DIRS:
                    continue
                if any(entry.rglob("*.md")):
                    found.add(entry.name)
        folders[lang] = found
    return folders


def _normalize(value: str) -> str:
    """Byte-for-byte the same normalization MCP's catalog loader uses.

    Kept identical to `_normalize` in inhand-docs-mcp's
    src/inhand_docs_mcp/catalog.py -- if these two ever diverge this script
    will happily write a catalog that MCP then refuses to load.
    """
    return " ".join(value.split()).casefold()


def build_lookup(catalog: dict) -> dict[str, list[tuple[str, str, str]]]:
    """Mirror MCP's global lookup table: normalized name -> owners.

    Each owner is (product_id, field, original_name) where field is one of
    "id", "display_name", "alias", "source_folder".
    """
    lookup: dict[str, list[tuple[str, str, str]]] = {}
    for product in catalog["products"]:
        named: list[tuple[str, str]] = [("id", product["id"])]
        named += [("display_name", value) for value in product["display_names"].values()]
        named += [("alias", alias) for alias in product["aliases"]]
        named += [("source_folder", folder) for folder in product["source_folders"]]
        for field, name in named:
            lookup.setdefault(_normalize(name), []).append((product["id"], field, name))
    return lookup


def registered_source_folders(catalog: dict) -> set[str]:
    registered: set[str] = set()
    for product in catalog["products"]:
        registered.update(product["source_folders"])
    return registered


def derive_id(folder_name: str) -> str:
    """Derive a URL-safe catalog id from a folder name.

    Rule (per project policy): collapse whitespace runs to a single hyphen,
    preserve case. Anything that still doesn't satisfy the MCP's URL-safe id
    regex is rejected -- that folder needs a human-chosen id.
    """
    candidate = re.sub(r"\s+", "-", folder_name.strip())
    if not _PRODUCT_ID.fullmatch(candidate):
        raise SyncError(
            f"cannot derive a URL-safe id from folder {folder_name!r} "
            f"(derived {candidate!r} does not match {_PRODUCT_ID.pattern!r})"
        )
    return candidate


_FIELD_LABELS = {
    "id": "id",
    "display_name": "display_names value",
    "source_folder": "source_folders entry",
}


def build_new_entry(
    folder_name: str,
    langs_present: list[str],
    lookup: dict[str, list[tuple[str, str, str]]],
) -> tuple[dict, list[tuple[str, str]]]:
    """Plan the entry for a new folder.

    Returns (entry, alias_removals) where alias_removals is a list of
    (owner_product_id, alias) pairs that must be deleted from existing
    entries so the new entry does not collide in MCP's global lookup table.
    Raises SyncError for any collision that is not a plain alias hand-off.
    """
    if not folder_name.isascii():
        raise SyncError(
            f"folder {folder_name!r} is not ASCII; a catalog id cannot be "
            "auto-derived. Register it manually in docs/product-catalog.json "
            "(id, kind, display_names, expected_languages, aliases as needed)."
        )
    product_id = derive_id(folder_name)

    alias_removals: list[tuple[str, str]] = []
    seen_keys: set[str] = set()
    for own_field, name in (
        ("id", product_id),
        ("display_names", folder_name),
        ("source_folders", folder_name),
    ):
        key = _normalize(name)
        if key in seen_keys:
            continue
        seen_keys.add(key)
        owners = lookup.get(key, [])
        hard = [owner for owner in owners if owner[1] != "alias"]
        if hard:
            owner_id, owner_field, owner_name = hard[0]
            raise SyncError(
                f"new folder {folder_name!r} would register {own_field} "
                f"{name!r}, which collides with the {_FIELD_LABELS[owner_field]} "
                f"{owner_name!r} of existing catalog entry {owner_id!r}. MCP "
                "would refuse to load the catalog (duplicate lookup name), so "
                "this is not auto-resolved: either add this folder to "
                f"{owner_id!r}'s source_folders, or register it manually with "
                "an explicit, non-colliding id/display_names."
            )
        for owner_id, _field, alias in owners:
            if (owner_id, alias) not in alias_removals:
                alias_removals.append((owner_id, alias))

    entry = {
        "id": product_id,
        "kind": "model",
        "display_names": {lang: folder_name for lang in langs_present},
        "aliases": [],
        "source_folders": [folder_name],
        "expected_languages": list(langs_present),
        "public": True,
    }
    return entry, alias_removals


def format_entry(entry: dict) -> str:
    """Render one catalog entry matching the file's existing indent style."""
    rendered = json.dumps(entry, indent=2, ensure_ascii=False)
    return "\n".join("    " + line if line else line for line in rendered.split("\n"))


def format_aliases(aliases: list[str], *, multiline: bool, ensure_ascii: bool) -> str:
    """Render an aliases array in the style the edited entry already uses.

    docs/product-catalog.json is not uniformly formatted: most entries are
    `json.dumps(indent=2, ensure_ascii=False)` output shifted by 4 spaces
    (fields at indent 6, array items at indent 8), while an older block of
    entries keeps each array on one line with \\uXXXX escapes. The style of
    the array being edited is detected and reproduced so the diff shows only
    the removed alias -- no reformatting noise.
    """
    if not multiline:
        return json.dumps(aliases, ensure_ascii=ensure_ascii)
    rendered = json.dumps(aliases, indent=2, ensure_ascii=ensure_ascii)
    return "\n".join(
        ("      " + line if index else line)
        for index, line in enumerate(rendered.split("\n"))
    )


def find_array_span(raw_text: str, start: int, key: str) -> tuple[int, int] | None:
    """Return (open_bracket, end) of the array value of `key` after `start`."""
    key_at = raw_text.find(f'"{key}":', start)
    if key_at == -1:
        return None
    open_at = raw_text.find("[", key_at)
    if open_at == -1:
        return None
    index = open_at + 1
    in_string = False
    escaped = False
    while index < len(raw_text):
        char = raw_text[index]
        if in_string:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                in_string = False
        elif char == '"':
            in_string = True
        elif char == "]":
            return open_at, index + 1
        index += 1
    return None


def remove_alias(raw_text: str, catalog: dict, product_id: str, alias: str) -> str:
    """Delete one alias from one existing entry, in place, in the raw text."""
    marker = f'\n      "id": "{product_id}",\n'
    start_of_entry = raw_text.find(marker)
    if start_of_entry == -1 or raw_text.find(marker, start_of_entry + 1) != -1:
        raise SyncError(
            f"could not locate exactly one catalog entry with id {product_id!r} "
            "in docs/product-catalog.json; refusing to edit its aliases "
            f"automatically. Remove the alias {alias!r} by hand."
        )
    products = [item for item in catalog["products"] if item["id"] == product_id]
    if len(products) != 1:
        raise SyncError(f"catalog has {len(products)} entries with id {product_id!r}")
    remaining = [
        item for item in products[0]["aliases"] if _normalize(item) != _normalize(alias)
    ]

    span = find_array_span(raw_text, start_of_entry, "aliases")
    if span is None:
        raise SyncError(
            f"could not locate the aliases array of catalog entry {product_id!r}; "
            f"remove the alias {alias!r} by hand."
        )
    open_at, end_at = span
    current = raw_text[open_at:end_at]
    try:
        current_aliases = json.loads(current)
    except json.JSONDecodeError:
        current_aliases = None
    if current_aliases != products[0]["aliases"]:
        raise SyncError(
            f"the aliases array of catalog entry {product_id!r} does not read back "
            f"as expected; remove the alias {alias!r} by hand."
        )
    # Keep the parsed catalog in step so a second removal on the same entry
    # still validates against what the text now holds.
    products[0]["aliases"] = remaining
    replacement = format_aliases(
        remaining,
        multiline="\n" in current,
        ensure_ascii="\\u" in current,
    )
    return raw_text[:open_at] + replacement + raw_text[end_at:]


def splice_entries(raw_text: str, entries: list[dict]) -> str:
    if not raw_text.endswith(TAIL):
        raise SyncError(
            "docs/product-catalog.json does not end with the expected "
            f"{TAIL!r} tail; refusing to splice to avoid corrupting the file."
        )
    idx = len(raw_text) - len(TAIL)
    body = ",\n".join(format_entry(entry) for entry in entries)
    return raw_text[:idx] + ",\n" + body + raw_text[idx:]


def discover_represented_folders(catalog: dict) -> set[str]:
    """Compute the exact 'represented' folder set using MCP's own validator rules.

    Mirrors validate_catalog_for_mcp.main(): includes every top-level docs/{en,zh}
    folder containing indexable Markdown PLUS every registered product's
    source_folders referenced by a downloadable PDF/ZIP/STP asset.
    """
    raw_files = mcp_val.git_tracked_doc_files()
    # Filter to existing files on disk so local/working-tree deletions are reflected
    files = [p for p in raw_files if (REPO_ROOT / p).exists()]
    md = mcp_val.indexable_markdown(files)
    pdf = mcp_val.indexable_pdfs(files)

    report = mcp_val.Report()
    products = []
    for item in catalog.get("products", []):
        try:
            products.append(mcp_val._parse_product(item))
        except mcp_val.CatalogValidationError:
            continue
    mcp_catalog = mcp_val.Catalog(products, report)

    represented: set[str] = {
        path.split("/")[2] for path in md if len(path.split("/")) > 3
    }
    for path in pdf:
        parts = path.split("/")
        if len(parts) <= 3:
            continue
        try:
            product = mcp_catalog.for_asset(parts[2], parts[-1])
        except mcp_val.CatalogValidationError:
            continue
        represented.update(product.source_folders)
    return represented


def _find_entry_object_span(raw_text: str, product_id: str) -> tuple[int, int] | None:
    """Return (obj_start, obj_end) for the JSON object with `"id": product_id`."""
    marker = f'"id": "{product_id}"'
    pos = raw_text.find(marker)
    if pos == -1 or raw_text.find(marker, pos + 1) != -1:
        return None
    # Walk backward to the opening '{' of this product object
    open_brace = raw_text.rfind("{", 0, pos)
    if open_brace == -1:
        return None
    # Walk forward tracking brace depth and strings to find matching '}'
    depth = 0
    in_str = False
    esc = False
    idx = open_brace
    while idx < len(raw_text):
        ch = raw_text[idx]
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
        else:
            if ch == '"':
                in_str = True
            elif ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0:
                    return open_brace, idx + 1
        idx += 1
    return None


def prune_orphan_folders(
    raw_text: str, catalog: dict, orphan_folders: list[str]
) -> tuple[str, list[str], list[tuple[str, str]]]:
    """Remove vanished source_folders (and drop entries left with 0 source_folders).

    Returns (updated_raw_text, dropped_product_ids, trimmed_folder_pairs).
    Preserves existing formatting for untouched entries whenever possible.
    """
    orphan_set = set(orphan_folders)
    dropped_ids: list[str] = []
    trimmed_pairs: list[tuple[str, str]] = []
    updated_text = raw_text
    surgical_ok = True

    new_products = []
    for prod in catalog["products"]:
        pid = prod["id"]
        old_sf = list(prod["source_folders"])
        kept_sf = [sf for sf in old_sf if sf not in orphan_set]
        removed_sf = [sf for sf in old_sf if sf in orphan_set]
        if not removed_sf:
            new_products.append(prod)
            continue

        if not kept_sf:
            dropped_ids.append(pid)
            if surgical_ok:
                span = _find_entry_object_span(updated_text, pid)
                if span is None:
                    surgical_ok = False
                else:
                    start, end = span
                    # Include leading indentation on start line
                    line_start = updated_text.rfind("\n", 0, start)
                    cut_start = line_start + 1 if line_start != -1 else start
                    # If followed by a comma + newline, remove trailing comma & newline
                    after = updated_text[end:]
                    m_after = re.match(r"[ \t]*,[ \t]*\r?\n", after)
                    if m_after:
                        updated_text = updated_text[:cut_start] + updated_text[end + m_after.end():]
                    else:
                        # Last element in array: remove preceding comma & newline
                        before = updated_text[:cut_start]
                        m_before = re.search(r",[ \t]*\r?\n$", before)
                        if m_before:
                            updated_text = before[:m_before.start()] + updated_text[end:]
                        else:
                            surgical_ok = False
        else:
            for sf in removed_sf:
                trimmed_pairs.append((pid, sf))
            prod_copy = dict(prod)
            prod_copy["source_folders"] = kept_sf
            new_products.append(prod_copy)
            if surgical_ok:
                span = _find_entry_object_span(updated_text, pid)
                if span is None:
                    surgical_ok = False
                else:
                    sf_span = find_array_span(updated_text, span[0], "source_folders")
                    if sf_span is None:
                        surgical_ok = False
                    else:
                        s_open, s_end = sf_span
                        cur_arr = updated_text[s_open:s_end]
                        repl = format_aliases(
                            kept_sf,
                            multiline="\n" in cur_arr,
                            ensure_ascii="\\u" in cur_arr,
                        )
                        updated_text = updated_text[:s_open] + repl + updated_text[s_end:]

    expected_catalog = dict(catalog)
    expected_catalog["products"] = new_products

    if surgical_ok:
        try:
            parsed = json.loads(updated_text)
            if parsed == expected_catalog:
                catalog["products"] = new_products
                return updated_text, dropped_ids, trimmed_pairs
        except json.JSONDecodeError:
            pass

    # Safe deterministic fallback if surgical formatting encountered an edge case
    catalog["products"] = new_products
    return json.dumps(expected_catalog, indent=2, ensure_ascii=False) + "\n", dropped_ids, trimmed_pairs


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Report what would change without writing; exit non-zero if so.",
    )
    parser.add_argument(
        "--max-prune",
        type=int,
        default=MAX_AUTO_PRUNE,
        help=f"Safety fuse: max vanished source folders to auto-prune in one run (default {MAX_AUTO_PRUNE}).",
    )
    args = parser.parse_args()

    raw_text = CATALOG_PATH.read_text(encoding="utf-8")
    catalog = json.loads(raw_text)

    folders_by_lang = discover_markdown_folders()
    all_discovered = folders_by_lang["en"] | folders_by_lang["zh"]
    registered = registered_source_folders(catalog)

    # 1. Detect newly added Markdown-bearing folders
    new_folders = sorted(all_discovered - registered)

    # 2. Detect vanished source_folders using MCP validator's exact represented set
    represented = discover_represented_folders(catalog)
    orphan_folders = sorted(registered - represented)

    problems: list[str] = []
    prune_list: list[str] = []
    if orphan_folders:
        if len(orphan_folders) > args.max_prune:
            problems.append(
                f"safety fuse tripped: {len(orphan_folders)} registered source folder(s) "
                f"disappeared (exceeds --max-prune={args.max_prune}): {orphan_folders}. "
                "Refusing to auto-prune; verify whether folders were accidentally deleted."
            )
        else:
            prune_list = orphan_folders

    # Build lookup against the post-prune catalog so a case-only / whitespace
    # folder rename (old folder pruned + new folder added in the same run)
    # does not self-collide with the entry being pruned.
    if prune_list:
        orphan_set = set(prune_list)
        post_prune_products = []
        for prod in catalog["products"]:
            kept_sf = [sf for sf in prod["source_folders"] if sf not in orphan_set]
            if kept_sf:
                p_copy = dict(prod)
                p_copy["source_folders"] = kept_sf
                post_prune_products.append(p_copy)
        lookup = build_lookup({"products": post_prune_products})
    else:
        lookup = build_lookup(catalog)

    new_entries: list[dict] = []
    alias_removals: list[tuple[str, str]] = []
    for folder_name in new_folders:
        langs_present = sorted(
            (lang for lang in LANGUAGES if folder_name in folders_by_lang[lang]),
            key=LANGUAGES.index,
        )
        try:
            entry, removals = build_new_entry(folder_name, langs_present, lookup)
        except SyncError as error:
            problems.append(str(error))
            continue
        for owner_id, alias in removals:
            key = _normalize(alias)
            lookup[key] = [owner for owner in lookup.get(key, []) if owner[1] != "alias"]
            if (owner_id, alias) not in alias_removals:
                alias_removals.append((owner_id, alias))
        for field, name in (
            ("id", entry["id"]),
            ("display_name", folder_name),
            ("source_folder", folder_name),
        ):
            lookup.setdefault(_normalize(name), []).append((entry["id"], field, name))
        new_entries.append(entry)

    if new_entries:
        print(f"sync_product_catalog: {len(new_entries)} new product(s) to register:")
        for entry in new_entries:
            print(f"  + {entry['id']} (source_folders={entry['source_folders']!r})")

    if prune_list:
        print(f"sync_product_catalog: {len(prune_list)} vanished source folder(s) to auto-prune:")
        for folder in prune_list:
            print(f"  - {folder}")

    def report_alias_removals(verb: str) -> None:
        for owner_id, alias in alias_removals:
            print(
                f"sync_product_catalog: alias {alias!r} {verb} from {owner_id!r} "
                "(folder now has independent docs)"
            )

    if args.check:
        report_alias_removals("will be removed")
        if problems or new_entries or prune_list:
            if problems:
                print("sync_product_catalog: manual action required:", file=sys.stderr)
                for problem in problems:
                    print(f"  - {problem}", file=sys.stderr)
            print("sync_product_catalog: --check mode, not writing.")
            return 1
        print("sync_product_catalog: catalog already up to date; nothing to do.")
        return 0

    if new_entries or prune_list:
        new_text = raw_text
        try:
            for owner_id, alias in alias_removals:
                new_text = remove_alias(new_text, catalog, owner_id, alias)
        except SyncError as error:
            print("sync_product_catalog: manual action required:", file=sys.stderr)
            print(f"  - {error}", file=sys.stderr)
            for problem in problems:
                print(f"  - {problem}", file=sys.stderr)
            return 1
        if prune_list:
            new_text, dropped_ids, trimmed_pairs = prune_orphan_folders(new_text, catalog, prune_list)
            for pid in dropped_ids:
                print(f"sync_product_catalog: pruned empty entry {pid!r}")
            for pid, sf in trimmed_pairs:
                print(f"sync_product_catalog: pruned vanished folder {sf!r} from {pid!r}")
        if new_entries:
            try:
                new_text = splice_entries(new_text, new_entries)
            except SyncError as error:
                print("sync_product_catalog: manual action required:", file=sys.stderr)
                print(f"  - {error}", file=sys.stderr)
                return 1
        CATALOG_PATH.write_text(new_text, encoding="utf-8", newline="\n")
        report_alias_removals("removed")
        print(f"sync_product_catalog: wrote {CATALOG_PATH.relative_to(REPO_ROOT).as_posix()}")
    elif not problems:
        print("sync_product_catalog: catalog already up to date; nothing to do.")

    if problems:
        print("sync_product_catalog: manual action required:", file=sys.stderr)
        for problem in problems:
            print(f"  - {problem}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
