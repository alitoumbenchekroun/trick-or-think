# Cosmetic Shop — Requirements

## Overview
Players spend candy earned from correct answers to unlock and equip visual cosmetics
for their character and ghost companion. The shop must make every item clearly visible,
let players preview any item before buying, and correctly remove the default hat when
a custom hat is equipped.

---

## User Stories

### US-1 — Browse cosmetics
**As a** player,
**I want to** see all available cosmetics in a well-organised grid,
**so that** I can compare items and decide what to buy.

**Acceptance Criteria:**
- WHEN the shop opens THEN 8 cosmetic cards are displayed in a 2-column grid
- EACH card shows: item name, category badge (HAT / CAPE / TRAIL), price in ✦ candies, and ownership status (EQUIPPED / OWNED / price)
- Cards owned by the player use brighter text than locked cards
- The player's current candy balance is visible at all times in the top-right corner

### US-2 — Hover preview
**As a** player,
**I want to** hover over any cosmetic card and see it on the character in the preview panel,
**so that** I can see how it looks before spending candy.

**Acceptance Criteria:**
- WHEN the mouse hovers over a card THEN the live preview updates to show that cosmetic
- Hovering does NOT equip or purchase the item
- Unaffordable hovered cards show a "PREVIEW" tag and a teal border — not a gold one
- WHEN the mouse leaves all cards THEN the preview reverts to the currently equipped cosmetic

### US-3 — Purchase and equip
**As a** player,
**I want to** click a cosmetic I can afford to unlock and equip it,
**so that** I see it on my character immediately.

**Acceptance Criteria:**
- WHEN a player clicks an unowned affordable item THEN candy is deducted, the item is marked OWNED and EQUIPPED, and a confirmation notice appears for 2.5 s
- WHEN a player clicks an already-owned item THEN it is equipped immediately at no cost
- WHEN a player clicks an item they cannot afford THEN a "Need X ✦ candies" notice appears and the item is NOT purchased or equipped
- The gold selection border only appears on items the player owns or can afford

### US-4 — Hat replacement
**As a** player,
**I want to** see the ghost's default top-hat disappear when I equip a different hat,
**so that** hats don't stack on top of each other.

**Acceptance Criteria:**
- WHEN a custom hat (Wizard Hat, Pumpkin Crown, Math Halo) is equipped THEN the ghost's built-in top-hat is NOT drawn
- WHEN "Classic Top Hat" is selected or no hat is equipped THEN the ghost draws its default top-hat as normal
- The switch happens in real time inside the live preview panel AND during street / question-screen gameplay

### US-5 — Live preview fidelity
**As a** player,
**I want to** see the preview characters at a large, readable scale,
**so that** cosmetic details are clearly visible.

**Acceptance Criteria:**
- Player character and ghost are drawn at **1.8× scale** in the preview panel
- Cape cosmetics are drawn behind the player sprite (not in front)
- Trail particles appear below the player's feet
- The preview panel shows item name, status badge, and category beneath the characters
- Preview panel height is at least 460 px so both characters fit comfortably
