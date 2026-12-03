# UI Polish — Requirements

## Overview
Several UI areas had text alignment, layout, and discoverability problems
identified during playtesting. This spec tracks the full set of fixes applied
during the Kiroween hackathon polish pass.

---

## User Stories

### US-1 — House sign text alignment
**As a** player walking the street,
**I want** every house's sign to show its level number and subject name fully inside the sign board,
**so that** I can read which house is which without text spilling out.

**Acceptance Criteria:**
- WHEN a house is rendered THEN both sign lines (level and label) fit within the sign board width
- IF the label is too wide at 11 pt THEN font size is reduced (down to 6 pt minimum) until it fits
- Both lines are vertically centred within the 40 px sign height
- The fix applies to all 10 houses regardless of subject name length

### US-2 — Grimoire text centred
**As a** player reading the Grimoire,
**I want** the title, description, formula, and code spell to be centred in the detail panel,
**so that** the page feels balanced and easy to read.

**Acceptance Criteria:**
- WHEN a grimoire entry is selected THEN the title is centred horizontally in the detail panel
- Description text is centred
- "— FORMULA / IDEA —" section header is centred
- Formula value is centred
- "— CODE SPELL —" section header is centred
- Each line of the code spell is centred within the code block

### US-3 — Remove candy score from main menu
**As a** player on the main menu,
**I want** no candy score badge cluttering the top-right corner,
**so that** the menu looks clean and the balance is only shown in context (shop, HUD).

**Acceptance Criteria:**
- WHEN the main menu is displayed THEN no candy balance badge is drawn in the top-right corner
- The candy balance badge continues to appear in the in-game HUD and the shop screen

### US-4 — Remove redundant ctrl hint from question panel
**As a** player answering a question,
**I want** no keyboard-shortcut hint bar overlapping the bottom of the question panel,
**so that** the panel content is unobstructed and the layout is clean.

**Acceptance Criteria:**
- WHEN a question screen is displayed THEN the "Click/TAB selects a box | LEFT/RIGHT move cursor | ENTER = Validate | Course Lab = Theory" text bar is NOT drawn
- The footer area inside the panel is used only for feedback text ("TREAT! Correct!" / "NOOO!")

### US-5 — Superpower HUD discoverability
**As a** player encountering the potions for the first time,
**I want** the ghost to tell me about the superpowers at the start of a run,
**so that** I know the flasks at the bottom of the screen are interactive.

**Acceptance Criteria:**
- WHEN a new game starts THEN the ghost delivers a greeting message first
- AFTER the greeting clears (~8.5 s) THEN the ghost automatically delivers a second message explaining the 3 potions and their keys (1–2–3)
- The potion HUD is positioned **below** the question panel (not overlapping it)
- A "⚗ SUPERPOWERS · CLICK ONE" label appears above the three flask buttons
