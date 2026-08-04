#!/usr/bin/env python3
"""Merge raw glossary entries into a single alphabetically sorted glossary, then validate."""
import re, sys

RAW = ".kimi-code/tmp/glossary-raw.md"
OUT = "docs/glossary.md"
CONCEPTS = "docs/learning-graph/concept-list.md"

entries = {}
with open(RAW, encoding="utf-8") as f:
    content = f.read()
for block in re.split(r"\n(?=#### )", content):
    block = block.strip()
    m = re.match(r"#### (.+)", block)
    if m:
        term = m.group(1).strip()
        if term in entries:
            print(f"WARNING: duplicate entry for {term}")
        entries[term] = block

sorted_terms = sorted(entries.keys(), key=lambda t: t.lower().lstrip("0123456789-"))

with open(OUT, "w", encoding="utf-8") as out:
    out.write("# 术语表 Glossary of Terms\n\n")
    out.write("本术语表覆盖全书 200 个核心概念，按术语英文名的字母顺序排列；每条定义遵循 ISO 11179 规范（精确、简洁、单句、非循环）。")
    out.write("\n\n")
    out.write("\n\n".join(entries[t] for t in sorted_terms))
    out.write("\n")

print(f"Wrote {len(sorted_terms)} terms to {OUT}")

# ---------- validation ----------
errors = []

# 1. concept coverage
concept_names = []
with open(CONCEPTS, encoding="utf-8") as f:
    for line in f:
        m = re.match(r"^\d+\.\s+(.+?)\s*$", line)
        if m:
            concept_names.append(m.group(1))
missing = [c for c in concept_names if c not in entries]
extra = [t for t in entries if t not in concept_names]
if missing:
    errors.append(f"MISSING concepts: {missing}")
if extra:
    errors.append(f"EXTRA terms not in concept list: {extra}")

# 2. alphabetical order check
if sorted_terms != sorted(entries.keys(), key=lambda t: t.lower().lstrip("0123456789-")):
    errors.append("ordering check failed (internal)")

# 3. per-entry checks
single_sentence_fail = []
starts_with_term = []
no_example = []
xref_broken = []
for term in sorted_terms:
    block = entries[term]
    lines = [l for l in block.split("\n") if l.strip()]
    # definition = first non-header, non-empty line
    definition = lines[1] if len(lines) > 1 else ""
    if definition.count("。") != 1 or not definition.endswith("。"):
        single_sentence_fail.append(term)
    if definition.startswith(term):
        starts_with_term.append(term)
    if "**Example:**" not in block:
        no_example.append(term)
    for sm in re.finditer(r"See also: (.+)", block):
        for ref in sm.group(1).split(","):
            ref = ref.strip().rstrip("。")
            if ref and ref not in entries:
                xref_broken.append(f"{term} -> {ref}")

if single_sentence_fail:
    errors.append(f"NOT single-sentence definitions ({len(single_sentence_fail)}): {single_sentence_fail}")
if starts_with_term:
    errors.append(f"definitions starting with term: {starts_with_term}")
if xref_broken:
    errors.append(f"BROKEN cross-references: {xref_broken}")

# 4. placeholder check
with open(OUT, encoding="utf-8") as f:
    final = f.read()
for pat in ["TODO", "PLACEHOLDER", "FIXME", "待补充", "待完善", "待填写", "此处省略", "XXX"]:
    if pat in final:
        errors.append(f"placeholder found: {pat}")

# stats
total_chars = sum(len(entries[t].split("\n")[2] if len(entries[t].split("\n")) > 2 else "") for t in sorted_terms)
def_lens = []
for t in sorted_terms:
    lines = [l for l in entries[t].split("\n") if l.strip()]
    def_lens.append(len(lines[1]))
avg_len = sum(def_lens) / len(def_lens)
xref_count = sum(len(re.findall(r"See also: ", entries[t])) for t in sorted_terms)

print(f"concepts in list: {len(concept_names)}, entries: {len(entries)}")
print(f"avg definition length: {avg_len:.1f} chars (min {min(def_lens)}, max {max(def_lens)})")
print(f"example coverage: {len(sorted_terms) - len(no_example)}/{len(sorted_terms)}")
print(f"See also blocks: {xref_count}, broken: {len(xref_broken)}")
print(f"terms without example: {no_example}")

if errors:
    print("\nVALIDATION ERRORS:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("\nALL VALIDATION CHECKS PASSED")
