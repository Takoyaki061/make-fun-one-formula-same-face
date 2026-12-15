# Candidates (DeepSeek down: HTTP 403; own drafts)

## V1 — prompt-only
One long prompt repeated in 3 scenes, no slots/checklist structure.
Critique: no reusability slots, weak checklist — loses criteria 4-5.

## V2 — lock blocks + template + scenes + checklist
FACE LOCK (checkable features incl. mole side, eye spacing, hairline), STYLE+LIGHT LOCK (medium, palette, key/rim direction, colour temp), TEMPLATE with {scene/pose/wardrobe/camera} defaults + negative, 3 scenes reusing locks, PASS/FAIL checklist. Swap FACE block to reuse for another character.
Critique: covers all 5 criteria; must stay tight under 1000 chars.

## V3 — seed/character-sheet version
Relies on seed + reference image instructions.
Critique: not portable to a stranger / other tools; face features under-specified.

## Pick
V2. Revised after first run: add hands/eyes check and "change only the slot, never the locks" reroll rule.
