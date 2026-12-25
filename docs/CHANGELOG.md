# Changelog

## v0.9.15 — public PS2 and PSP release

- Published the PS2 fixes from test builds v0.9.9 through v0.9.15.
- Updated the PSP title footer and kept the v0.9.8 game content.
- Credited ArmedNeko45 for proofreading.

## v0.9.15 — PS2 Objectives stage label test build, 2026-12-24

- Restore the Stage label before the number in the Objectives pop-up.
- Restore Final Stage for the original final-stage footer. Keep the stage
  titles and the original numbering rules.
- Verify both footer layouts through the native text renderer, including
  one- and two-digit stage numbers. In-game visual testing is pending.

## v0.9.14 — PS2 Parts and Pilot Training test build, 2026-12-24

- Localize the remaining standalone Unit Upgrade title strings.
- Copy the complete Remove label in the Parts menu, including its terminator.
- Separate the Raise Stats PP labels from their values, align the resulting
  stat before the opening parenthesis, and center the gain inside the brackets.
- Use PP Cost in Learn Skills and keep current and purchasable skill names
  within their columns. Reword overflowing descriptions to fit two lines.
- Verify all 104 skill description lines, the Parts copy, and numeric
  alignment with the native font routines. In-game visual testing is pending.

## v0.9.13 — PS2 popup and intermission alignment test build, 2026-12-24

- Widen the battle Counter action menu and center all three action labels.
- Widen the unit upgrade selection window to fit Weapons and center its
  entries. Center both Pilot Training choices within their existing window.
- Translate the unit upgrade screen heading as Unit Upgrade.
- Align the intermission Scene label, number and title vertically. Right-align
  Funds, Turns, Stages Cleared and Sorties at the same numeric column edge.
- Right-align the Save and Load Data footer values, leaving room for the
  Funds and Scene labels, empty placeholders and eight-digit fund totals.
- Native draw and string checks passed. The build verifies the ISO9660/UDF
  executable readback and version footer. In-game visual verification remains
  pending.

## v0.9.12 — PS2 search, menu and battle HUD test build, 2026-12-24

- Center Skill Search and Ability Search entries using the actual native font
  advances. Translate the Allied Units Mobility, Armor and empty Parts labels.
- Translate all remaining System settings help lines and the End Phase prompt.
- Right-align Will requirements and EN costs before their opening parentheses;
  center the current amounts within the parentheses in both weapon data modes.
- Refit all sixteen large and small forecast action badges to their actual
  36px and 24px native frames, including AT, CT, EVD and DEF. Increase the
  active Spirit label separation on both sides and translate Soul.
- Clear the entire original Japanese lettering area on both battle Will plates.
- Native menu, help, weapon numeric, dialogue and texture bounds checks passed.
  ISO9660/UDF readback and the version footer are checked by the build.
  In-game visual and physical PS2 verification remain pending.

## v0.9.11 — PS2 font weight test build, 2026-12-24

- Preserve the original 80px Genei LateGo outlines in the 96px native atlas.
  Previously, fitting those outlines into 20px hinted bounds multiplied the
  width of `l` by 1.60 and `i` by 1.45.
- All 85 visible Latin glyphs retain their natural high-resolution horizontal
  shape and the established baseline. The 86-entry advance table, including
  the space, remains byte-identical, keeping dialogue and UI fit unchanged.
- Native width, texture sampling bounds, glyph upload, Japanese fallback and
  dialogue wrap checks passed. In-game visual verification is pending.

## v0.9.10 — PS2 dialogue wrapping test build, 2026-12-24

- Reflow overflowing campaign dialogue after native name substitution, using
  the original font width and up to three rows before reducing the width.
- If three rows are insufficient, apply one horizontal dimension to the
  entire page. Preserve original glyph height, text color and row positions.
- Preserve fitting authored line breaks and plain system messages.
  Native dialogue text, script commands and save data retain their formats.
- Verified the native extraction, width measurement, draw arguments, Latin
  glyph vertices and editable-name expansion. In-game visual and hardware
  performance verification remain pending.

## v0.9.9 — PS2 UI and proofreading test build, 2026-12-24

- Adjusted Rename and character setup positions, centered weapon flag glyphs
  and parenthesized SP/Will/EN values, and changed the space terrain label to S.
- Localized active Spirit icons, including Flash; shortened eight Spirit
  descriptions to fit the narrower Spirit Search panel.
- Expanded native skill-name scratch rows and shortened overly wide status
  skill labels (Shield Def, Assist Atk and Comp. Spirit).
- Applied the approved campaign corrections and standardized Souichi Yagumo
  in the current translation and PS2 database, library and campaign strings.
- Updated 970 reviewer proposal cells across both proofreading sheets and
  rewrapped 18 affected rows. All 18 pass the sheet fit checks.
- Native font execution, ISO9660/UDF resource readback and the v0.9.9 title
  footer were verified. In-game visual and physical PS2 playtesting are pending.

## v0.9.8 — PS2 scenarios 29 and 30

- Restored the original Portable battle order on PS2. Aqua sorties in the
  Dragoon in scenario 29 and rejoins Hugo in Garmraid Blaze or Cerberus
  Ignited in scenario 30.
- Verified the native PS2 deployment loader and both route endings.
- Stamped both title screens v0.9.8. PSP changes are limited to the version.
- Packaged bare xdelta patches for both Japanese ISOs and public v0.9.7.
  [Release notes](releases/v0.9.8.md)

## Public v0.9.7 — PS2 Learn Skills, Level Up, and Parts fixes

- Released the PS2 v0.9.7 test ISO with its Learn Skills, Level Up, and
  Parts corrections. It retains the battle forecast fix from v0.9.5.
- Stamped the PSP title screen v0.9.7 to match the PS2 release.
- Packaged bare xdelta patches from the Japanese ISOs and public v0.9.5
  for both platforms.
  [Release notes](releases/v0.9.7.md)

## v0.9.7 — PS2 Level Up and Parts test build, 2026-12-03

- Translated the Level Up heading and gave its post-battle skill formatter
  six independent 256-byte rows. Long skill names and levels now draw on
  their own rows.
- Fit Parts inventory names to the space before the Left and Total counts.
  High Performance Sight and Anti-Beam Coating retain their full names.
- Verified the native Level Up writer and draw calls, 39 Parts name cases,
  and the v0.9.6 skill confirmation regressions.

## v0.9.6 — PS2 Learn Skills test build, 2026-12-03

- Fixed the translated Learn Skills confirmation. Its opening text now
  copies through the terminator and works at any byte alignment.
- Verified the native confirmation, purchase, and cancellation handlers for
  Leadership, EXP Up, and Attacker, including exact and insufficient PP.
  The test build inherits the PS2 forecast fix from public v0.9.5.

## Public v0.9.5 — PS2 player-turn freeze fix

- Released the hardware-confirmed PS2 forecast fix with the same ISO as the
  v0.9.5 test. It fixes five forecast label copies, including Attack and
  No Counter in the player action row.
- Stamped the PSP title screen v0.9.5 to match the PS2 release. PSP game
  content comes from public v0.9.0.
- Full patches from the Japanese ISOs and upgrades from public v0.9.0 are
  available for both platforms. [Release notes](releases/v0.9.5.md)

## Project credits — 2026-11-11

- Credited **pow** as project lead and **Melfice** as playtester in the README.

## Public v0.9.0 — 2026-11-11

- Shared PSP/PS2 release of the local .59–.61 changes: PSP New Game balance
  selection, MP EVA display name and Funds/PP status spacing.
- Regenerated both native title footers with v0.9.0 and the project credit.
- Full Japanese-source patches and exact public v0.4.58 upgrades are bare
  xdelta files with a shared Retro Trans Tools manifest and decoded checks.
- See [release notes](releases/v0.9.0.md) for balance behavior and pending
  gameplay save/reload and status-screen playtesting.

## Romhacking screenshots — 2026-11-11

- Resized all 11 images in `romhacking/` to 480 × 272 pixels.

## Local PSP v0.4.61 — 2026-11-11

- Added a balance selector after Finish Settings in New Game. Choose
  **PS2 - Original** for the original shared-unit HP and funds rewards or
  **PSP - Harder** for PSP values. PSP is selected by default.
- Added save-tail persistence and restoration before unit loading. Older
  saves without the extension select PSP balance.
- Verified all 512 HP/reward records in both modes, native menu controls and
  save serialization. Both choices reached the opening in isolated PPSSPP.
  Live gameplay save/reload remains pending. See `docs/psp_difficulty.md`.

## Project artwork — 2026-11-11

- Created an SRW MX social preview matching the supplied navy-and-cream
  reference, with PlayStation 2 / PSP labeling and the retro-trans credit.
  The upload JPEG is 1774 by 887 pixels and 333,083 bytes.

## Local PSP / PS2 v0.4.60 — 2026-11-10

- Shortened the enemy status reward labels to **Funds** and **PP** to leave
  room for the existing five-digit and three-digit value fields. Both builds
  include the MP EVA name fix and regenerate their native title footers.

## Local PSP / PS2 v0.4.59 — 2026-11-10

- Shortened the shared Mass-produced EVA display name to **MP EVA** so it
  fits before Lv on the status screen. The native glyph width drops from
  127 to 54 pixels on PSP and from 193 to 80 on PS2.
- Both candidates build from public v0.4.58 and regenerate their native
  title footers. Story dialogue and the canonical full name are retained.

## Public v0.4.58 — 2026-11-09

- Shared PSP and PS2 release of the Team Attack caption and name corrections.
  PSP also includes the Chapter 55 Outer Space load fix, replayed on the
  supplied save in v0.4.57. See [release notes](releases/v0.4.58.md).

## Local PSP / PS2 v0.4.58 — 2026-11-09 (Team Attack caption)

- Translated the native Combination Attack battle caption as **Team Attack**
  to match the menus. The full label fits the existing 88-pixel field on
  both platforms. The native palette and adjacent captions are preserved.
- PSP builds from v0.4.57 with the Chapter 55 fix. PS2 builds from v0.4.55.
  Both use regenerated v0.4.58 title footers. The caption was checked in
  the built ISOs. In-battle display remains to be tested.

## Local PSP v0.4.57 — 2026-11-09 (Chapter 55 stage load)

- Fixed the Outer Space stage load from the supplied Scene 10 save. Its
  English script did not fit the remaining space in the native script pool.
  The loader now has dedicated storage for this stage when its normal
  allocation fails. Dialogue, map data and the save format are unchanged.
- Nine native allocation and cleanup cases pass. The v0.4.57 title footer
  is regenerated, and local v0.4.55 name corrections are retained.
- Replayed the supplied save through the opening, scripted battle, deployment,
  populated objectives and normal unit controls in isolated PPSSPP. The full
  script matched the ISO through deployment, and the save was unchanged.
- The v0.4.56 map-pool prototype was rejected: the opening played, but a
  later battle resource read overwrote the script. Use v0.4.57 instead.

## Local PSP / PS2 v0.4.55 — 2026-11-08 (name consistency and width)

- Corrected the stale Galfa Emperor short-speaker alias to Gulfer Emperor,
  matching the refreshed Akurasu MX Mech List and existing faction decision.
  Thirteen labels in two native script blocks are corrected per platform;
  two PSP / three PS2 lines rewrap to retain the native dialogue width limits.
- Shortened Mass-produced Great Mazinger to MP Great Mazinger, including
  all eight numbered forms. MP means mass-produced. The base label measures
  120 pixels on PSP (previously 193) and 187 on PS2 (previously 300).
- Updated current glossary, speaker sources and display-name inputs. All
  script commands, unrelated strings, script-sector allocations and native
  unit-name pointers are preserved. Four structural regression checks cover
  all 203 command streams, word-preserving reflow and all nine short names.
- Local .55 candidates build over public .54, retaining previous fixes and
  regenerating exact native title footers. Fresh in-game confirmation remains
  pending. No release requested for this build.

## Public v0.4.54 — 2026-11-08

- Shared PSP/PS2 release of the local .48–.54 fixes: PSP upgrade-bonus
  overflow correction, fourteen additional battle captions and HM Black Selena.
- Full Japanese-source patches and exact public .47 upgrades are bare xdelta
  files. Retro Trans Tools manifests, decoded round trips, checksums and
  current native/ISO evidence accompany the release.
- Native bonus checks cover 57 cases. Earlier PS2 fixes are rechecked against
  the current executable. New live gameplay and reporter-save confirmation
  remain pending. See `docs/releases/v0.4.54.md`.

## Local PSP / PS2 v0.4.54 — 2026-11-08 (short unit name)

- Shortened High-maneuver Black Selena to HM Black Selena, as requested,
  to prevent overlap with PP in Pilot Training. Updated both platform name
  tables, current glossary and aliases; HM means High-maneuver.
- Native font widths drop from 177 to 104 pixels on PSP and 269 to 159 on
  PS2. The same Strg entry 204, pointers and string allocations are retained;
  only that terminated name and regenerated v0.4.54 title footers change.
- Both candidates build over .53 and retain previous caption and crash
  fixes. Actual ISO name/footer and complete-file verification records are
  `work/output/psp_unit_name_0.4.54_verification.json` and its PS2 counterpart.
  Fresh in-game confirmation remains pending. Local only; no release requested.

## Local PSP / PS2 v0.4.53 — 2026-11-08 (AT Field caption)

- Added native AT Field Neutralized battle artwork on both platforms, using
  the existing menu/map wording. Refreshed Akurasu MX terms; no matching
  neutralization entry. Sword Cut was already translated and stays unchanged.
- The full label fits at a 17-pixel cap height without horizontal rescaling.
  Preserved the previous caption's black descenders on the row immediately
  above, adjacent labels, native palettes and all twenty earlier captions.
- Four focused tests pass against actual .52 resources. Both candidates build
  over .52 with regenerated exact v0.4.53 native title footers. ISO caption,
  footer and complete-output checks are recorded in
  `work/output/battle_captions_0.4.53_verification.json`; the PSP upgrade-bonus
  correction is retained. Fresh in-game validation remains pending.
  Local builds only; no release requested.

## Local PSP / PS2 v0.4.52 — 2026-11-08 (four battle captions)

- Added native Nattoru Bullet, Ship Support Attack, Field Pierced and
  God Hand Final artwork on both platforms, retaining the existing glossary
  wording. Refreshed Akurasu Mech Abilities for God Hand Final; the other
  three retain the menu/map terms where Akurasu supplies no matching entry.
- Rechecked the repeated Cannot Attack and Open Get reports: both are already
  present in the local bases and remain unchanged. All sixteen earlier
  registered captions, native palettes and neighboring artwork are preserved.
- Six focused tests pass against actual PSP .51 / PS2 .50 resources,
  including rejection of a crop extending into adjacent Beam Coat lettering.
  All four full labels fit at 15–18-pixel cap heights without rescaling.
- PSP builds over .51 to retain the upgrade-bonus crash correction; PS2 builds
  over .50. Exact native v0.4.52 title footers are regenerated. Local candidates
  pass full output hashes, actual ISO caption/footer readbacks and PS2 UDF
  readbacks. PSP BOOT/EBOOT match the .51 executable covered by 57 native cases.
  Evidence: `work/output/battle_captions_0.4.52_verification.json`.
  Fresh in-game validation remains pending. No release requested.

## Local PSP v0.4.51 — 2026-11-07 (upgrade-bonus crash)

- Reproduced a matching public .47 fault: Full Armor Hyaku Shiki Kai's
  53-byte encoded name overflows a 52-byte bonus-window field. Its last byte
  damages the return-context pointer used after weapon-bonus selection.
- Moved temporary name copies in both unit/weapon bonus draws to existing
  stack scratch space. Full names, upgrade values, selection logic and
  save format are preserved; the unit-menu variant also protects the next
  window's vtable.
- Native checks cover all 512 database name lengths and 57 corrected draw
  cases, all bonus rows, long/short names, protagonist name variants, and
  both parent screens' return-context reads. Reporter-save/live confirmation
  remains pending. See `docs/psp_upgrade_bonus_crash.md`.
- Includes the pending .48-.50 captions over exact public PSP .47 and
  regenerates the v0.4.51 native footer. Full output hash, executable/caption
  and footer readbacks pass; all other disc bytes and file layouts match .47.
  Added a 13 KB local .47-to-.51 tester patch with a complete decode/hash
  round-trip check. Local build only; no new release.

## Local PSP / PS2 v0.4.50 — 2026-10-29 (six battle captions)

- Translated the native Open Get, Cannot Attack, Sword Cut, Harmonic Field,
  After Image and Barrier captions on both platforms. Refreshed Akurasu
  Pilot/Mech Abilities terminology; retained the full glossary names.
- Preserved Cannot Attack's red warning shadow, the original palettes,
  adjacent images and all earlier caption fixes. English text fits the
  existing slots without horizontal rescaling; the narrow Harmonic Field
  and After Image slots use 9- and 10-pixel cap heights respectively.
- Preview inspection corrected the full Cannot Attack and Barrier source
  widths before building. Twelve tests pass, including source-edge checks,
  red/blue color checks, earlier-caption retention and unknown-source guards.
- Based on local .49 with regenerated native v0.4.50 title footers.
  Both complete output hashes, actual ISO captions/footers and PS2 UDF
  readbacks pass. All unrelated disc bytes match .49. Combined evidence:
  `work/output/battle_captions_0.4.50_verification.json`.
  Local candidates only; fresh in-game confirmation remains pending.

## Local PSP / PS2 v0.4.49 — 2026-10-27 (Double Attack caption)

- Translated the separate native Double Attack battle-animation caption on
  both platforms, matching the existing menu/map term. The full name fits
  the original 120-by-24-pixel field at 18-pixel cap height.
- Preserved the original palette and adjacent red Cannot Act artwork;
  extended the source guard to reject rectangles crossing into that label.
  Eight banner tests pass, including retention of .48 support captions.
- Based on local .48 with regenerated native v0.4.49 title footers.
  Both full output hashes, actual ISO artwork/footers and PS2 UDF readbacks
  pass; unrelated disc bytes are preserved. Combined evidence:
  `work/output/battle_double_attack_0.4.49_verification.json`.
  Local candidates only; fresh in-game confirmation remains pending.

## Local PSP / PS2 v0.4.48 — 2026-10-27 (support battle captions)

- Added the missing native battle-animation images for Support Attack and
  Support Defend on both platforms. These are independent of the menu/map
  translations and the previously translated Assist Attack caption.
- Refreshed Pilot Abilities terminology through `tools/akurasu_terms.py`.
  Both full English terms fit their original 84-by-24-pixel rectangles at
  15-pixel cap height, retaining the original palette and outlined style.
- Six regression tests pass across both platforms, including neighboring
  Assist Attack, Defend and Critical artwork, historical caption subsets,
  idempotence and refusal to overwrite unrecognized source pixels.
- Built over public .47, regenerating the exact native v0.4.48 title footer.
  Both complete output hashes, actual ISO captions/footers and PS2 UDF
  resource readbacks pass. All other disc bytes are preserved. Evidence:
  `work/output/battle_support_0.4.48_verification.json`. Local candidates
  only; fresh in-game confirmation remains pending.

## PSP / PS2 v0.4.47 — 2026-10-26 (shared release)

- Published [v0.4.47](https://github.com/retro-trans/SRW-MX-Portable/releases/tag/v0.4.47)
  with four bare full/original and public-.38 upgrade patches. All four pass
  complete Retro Trans Tools decode/hash round trips; all 12 uploaded assets
  match GitHub server-side SHA-256 digests. Exact native .47 footers match
  both final ISOs. The live Retro Trans Tools catalog matches the shared
  manifest, preserves older identities and provides direct original/.38
  routes on both platforms; all fourteen existing MX upgrade routes pass.
- Combined the local .39–.46 fixes: native battle captions, Sortie Prep,
  PSP Dendoh popup, PS2 rename fields, Turns/Funds alignment, Chapter-30
  lockout recovery and Objectives number typography. The user confirmed
  Earth Chapter 31 progression and the .46 size/alignment correction.
- Localized title/menu and story logos with metallic English lettering,
  retaining MX and the Portable badge where appropriate. Also replaced the
  separate native title-intro movie logos on both platforms.
- Translated both copyright pages, retaining all rights holders and the
  original platform years, plus the credited opening's final production card.
  Bounded video edits preserve audio, PES headers, timestamps, picture counts,
  GOP/display ordering and archive positions. All four streams fully decode.
- Both exact native v0.4.47 footers are regenerated and read back. Full ISO
  transformations protect unrelated resources. New branding/video playback
  and physical-console validation remain pending. See release notes for limits.

## Local PS2 v0.4.46 — 2026-10-26 (Objectives footer typography)

- Matched the chapter number to the adjacent title's 20-pixel Latin glyph
  size. Their shared top position now also produces a shared baseline;
  previously the 16-pixel number's baseline was about three pixels higher.
- Preserved the chapter values, titles, horizontal positions, and late-game
  footer behavior. Both regular PS2 builders include the guarded correction.
- Native checks exercise 30 chapter/origin cases and actual ASCII, SJIS and
  sprite geometry hooks. Local ISO verification and the regenerated v0.4.46
  title footer are recorded in the build report. The user subsequently
  confirmed the typography correction works great and requested a release.
- User confirms the preceding chapter-transition fix works and supplies
  an Earth Chapter 31 screenshot. This confirms reaching the next mission;
  the separate repeated-dialogue report remains open.

## Local PS2 v0.4.45 — 2026-10-26 (chapter-30 transition)

- Reproduced the v0.4.38 lockout: all seven stages Clear, no next chapter.
  Chapter 30's imported closing scene never called the completion check that
  had already run too early after chapter 29. Prior destination tests missed
  this actual command-flow gap.
- Added narrowly guarded native completion at the return to intermission and
  Stage Select population. The latter recovers the already-completed state,
  preserving route, clear counters and history. Both build paths include it.
- Native tests cover Earth/Space, normal ending and stuck-state recovery,
  late clear commitment, next-stage selection/history append, reentry,
  127 incomplete masks and other-state guards. Regenerated native v0.4.45
  footer; existing MAP/dialogue and prior local fixes are preserved.
- User subsequently confirmed working and supplied an Earth Chapter 31
  screenshot (2026-10-26). Local build only; no release requested. The
  separate dialogue report remains open.

## Reported DFC conversation audit — 2026-10-26 (no game build)

- Identified the screenshot's DFC-system line in actual public PS2 v0.4.38:
  chapter-29 `s0570:336`, command 692. The original PSP script contains the
  same line once. Much of the surrounding artificial-body/upgrade dialogue
  comes from original PS2 chapter-28 aftermath; PSP moved it into chapter 29.
- Confirmed the active ported chapter-28 aftermath instead shows Aqua mourning
  Hugo's disappearance. The reported first occurrence is still unknown, so
  runtime repetition remains unconfirmed. Added a source/ISO audit and
  preserved the screenshot. No script edit, local build or release.
- Checked actual PS2 v0.4.33/v0.4.36 ISOs: original PS2 chapter-28 aftermath
  and PSP chapter-29 events share 50 identical longer English strings.
  Public v0.4.38's chapter-28 port removes that earlier conversation. The
  reporter's chapter-28 build remains unknown; their exact-repeat reply is
  tentative, so the current runtime report remains open.

## Local PS2 v0.4.44 — 2026-10-26 (Turns / Funds alignment)

- Right-aligned both map-menu numeric values to a shared edge using their
  actual proportional font widths. Labels, values, formats, font size,
  panel dimensions and slide animation are preserved.
- Native checks reproduce the reported mismatch and cover 27 value/position
  cases plus 18 actual ASCII glyph-advance rows, including large values.
  Both regular PS2 build paths include the fix.
- Local test ISO retains v0.4.43's rename fix and regenerates the native
  footer as v0.4.44. PCSX2 visual confirmation is pending. No release requested.

## Local PS2 v0.4.43 — 2026-10-26 (unit rename fields)

- Fixed Garmraid Blaze's corrupted rename value by fitting Name/Reading into
  the existing editor storage consistently: 15/eight characters, unchanged
  save layout. Applied the existing PSP Cerberus Ignite editable default to
  PS2. Updated both regular PS2 build paths.
- Moved both values clear of their labels and gave the enlarged fields
  compact underline spacing without changing other screens.
- Native checks cover all defaults, saved/reset modes, maximum names,
  legacy defaults, 18 editing cases, field/control guards, actual window
  draws, widths and underlines. Local ISO includes the exact native v0.4.43
  footer. Fresh PCSX2 visual acceptance is pending; no release requested.
- Closed the earlier chapter-28 objectives-footer suspicion after the user
  clarified the screenshot was actually chapter 28. No story change made.

## Stage 29 fast-test helper v0.1.0 — 2026-10-25 (no game build)

- Prepared an optional PCSX2 cheat package for PS2 English v0.4.38, CRC
  3D263F53: refill SP after use and optionally retain an already-cast Awaken.
  Native execution checks pass 50 SP cases and the four-pilot Awaken loop.
- Included installation, Turbo/animation guidance and clean-save reproduction
  steps. No forced victory, stage skip or campaign/event flag edits. PCSX2
  in-game acceptance is pending; this is not a fix for the open story report.

## PS2 story-flow report audit — 2026-10-25 (no build)

- Recorded a separate objectives-footer mismatch: chapter-30 card followed by
  Objectives footer 28 / Tragedy Beneath the Moon. Both native objectives paths
  display correct 28/29/30 values with expected-state fixtures. Actual reported
  state is pending; the user moved elsewhere and deferred live investigation.
  No speculative patch or claimed fix.
- Resolved the linked Akurasu chart discrepancy against the original Japanese
  PSP ISO: its seven chapter-7 locations include What Gnaws at the Heart and
  Zeorymer Sorties at Dawn before the branch. Japanese Portable scenario list
  confirms stages 29/30 followed by the branch at 31. The chart omits Portable's
  reworked 29 and retains PS2 numbering here. Recorded the source exception;
  no campaign change or new build is needed for this discrepancy.
- Follow-up Earth-choice / Chapter-30 screenshots match the intended shared
  PSP stage before the split. Actual v0.4.38 native campaign-state checks
  retain Zeorymer Sorties at Dawn for both choices, then resolve Earth to
  Shine of the Red Dragon and Space to Break through the Falcon. This does
  not establish a full battle clear or resolve the earlier repetition report.
- Recorded the report of early route selection and repeated scenes. Actual
  public v0.4.38 loader tables have 203 unique scenes; 186 command arrays match
  original PS2 and 17 match the intentional PSP ports. Scene-call targets resolve.
- No combined command arrays found; runtime repetition/timing remains open.
  Reporter confirmed PCSX2 v2.6.3, English v0.4.38, stage 29. Its route choice
  exists in the original PSP closing scene before the added stage 30; closing
  guards retain original PS2 stage-29 operands. Await a reproduction checkpoint.
  Prior loader and campaign
  checks did not establish a complete mission-clear playthrough. No fix claimed.

## PSP v0.4.42 — 2026-10-24 (local Dendoh popup width)

- Widened the Dendoh form-choice popup in Choose Sortie Units from 128 to
  176 native pixels. Both full English names fit at the original font size;
  native centering and the selection highlight follow the wider window.
- Changed only the width instruction, retaining option names, form selection,
  input behavior and memory/save layouts. Added the fix to regular PSP builds.
- Native execution checks cover both selections, reproduce the old overflow
  and verify the new text/highlight geometry. The local ISO retains v0.4.41's
  fixes and regenerates the title credit/version as v0.4.42. Fresh in-game
  display remains pending; no public release was requested for this build.

## PSP / PS2 v0.4.41 — 2026-10-24 (local Sortie Prep header)

- Translated the remaining native Sortie Prep screen header. Its English term
  existed in the UI table, but the PSP graphic lacked a configured text box
  and the PS2 header had not been included in the native artwork pass.
- Fitted the full label without horizontal squeezing, preserving the palette,
  slanted bar, blue line, transparency and every pixel outside the text box.
- Added the replacement to regular PSP/PS2 build paths and regenerated both
  native title footers as v0.4.41. Local test builds only; in-game display
  remains pending.

## PSP / PS2 v0.4.40 — 2026-10-21 (local field captions)

- Translated the native Distortion Field and TE Sphere battle-animation labels
  on both platforms, using refreshed Akurasu terms. Retained v0.4.39's Critical
  and Shield Defense corrections and the earlier banner work.
- Registered separate PSP/PS2 coordinates for these differently packed labels.
  Full wording fits at an 18px cap height; neighboring captions and all other
  pixels are preserved. Four caption regression tests pass.
- Added verified caption-build records as incremental build baselines and
  regenerated both native title footers as v0.4.40. Local test builds only;
  fresh in-game display remains pending.

## PSP / PS2 v0.4.39 — 2026-10-19 (local battle captions)

- Translated the native Critical and Shield Defense battle-animation labels
  reported after v0.4.38. These are separate artwork from the translated menu
  terms and map banners. Both editions use the same two atlas rectangles.
- Retained full wording with 18px/16px cap heights, the white/blue outlined
  style, original palette and all neighboring pixels, including the red label.
- Regenerated both native title footers as v0.4.39. Local test builds only;
  fresh in-game display remains pending.

## PSP / PS2 v0.4.38 — 2026-10-19 (shared release)

- Published [v0.4.38](https://github.com/retro-trans/SRW-MX-Portable/releases/tag/v0.4.38).
  All four patches pass complete decode/hash round trips. All 12 uploaded
  assets match local hashes; the live Retro Trans Tools catalog matches the
  shared manifest and supplies direct original/v0.4.33 routes on both platforms.
- Combined the local v0.4.34–v0.4.38 fixes into a shared PSP/PS2 release:
  native battle banners, Parts layout, PSP rename fields, PS2 stage 28 port
  and the two approved Ritsu revisions.
- Regenerated both native title footers as v0.4.38. PSP keeps bottom-right
  outlined credits without a dark panel.
- Full and exact-public-v0.4.33 upgrade patches are bare `.xdelta` files for
  Retro Trans Tools. Release checks cover current ISO readback and native
  routines; fresh in-game visual acceptance and full playthrough remain pending.
- Release notes: `docs/releases/v0.4.38.md`.

## PSP v0.4.38 — 2026-10-19 (local unit-rename correction)

- Fixed Name/Reading field overlap that garbled Cerberus's upgraded name.
  Repacked the editor's existing space for 15 name and eight reading characters;
  updated editing and export together without changing save layout.
- Changed the editable upgrade default to the source-backed Cerberus Ignite
  spelling, which fits the native save slot. Safely bounded legacy loaded names.
- Included both approved Ritsu dialogue revisions and regenerated the native
  v0.4.38 footer. Native editing, bounds, relocation and complete disc checks pass.
- Local PSP test image only; fresh in-game visual acceptance remains pending.

## PS2 v0.4.37 — 2026-10-18 (local PSP stage 28 port)

- Replaced Chapter 28's opening, battle events and aftermath with the reviewed
  PSP versions, completing this section before the existing PSP stages 29–30.
- Carried over the single changed PSP deployment flag. Retained native PS2
  terrain, unit balance, all other scenes and the earlier fixes.
- Included both approved Ritsu dialogue revisions. Added stage 28 to regular
  PS2 story rebuilds and regenerated the native title footer as v0.4.37.
- Local test build only; full stage-28 battle-clear validation remains pending.

## Unbuilt translation corrections — 2026-10-18

- Applied the two approved Chapter 28 Ritsu revisions: "You can't see this
  face of mine" and "Enough talk. Die... and take Masaki's blood with you...!"
- Preserved both lines' meaning and added guarded overrides so reassembly
  retains the corrections. Chapter validation and PSP/PS2 font wrapping pass.
- Shared translation sources only; existing ISO images are unchanged.

## PSP / PS2 v0.4.36 — 2026-10-15 (local God Shadow banner)

- Translated the native battle-animation banner to God Shadow on both platforms,
  following Akurasu and the existing project term. The earlier English map
  banner was a separate asset.
- Retained the white/blue outlined style with an 18px cap height. Preserved
  the neighboring red EN label, existing translated captions, palettes and
  every other atlas pixel; added a guard against including red lettering.
- Preserved the v0.4.35 Parts layout and crash fix. Updated both native title
  footers to v0.4.36. Local builds only; fresh in-game display remains pending.

## PSP / PS2 v0.4.35 — 2026-10-15 (local Parts layout correction)

- Moved PSP equipped-part names left by 30px and fitted longer names within
  the remaining field, restoring the font dimensions after each draw.
- Rewrapped all 37 part descriptions for each platform's native panel and
  font advances. Preserved complete wording, effects and numeric values.
- Native execution checks name coordinates and description widths. PSP rows
  fit within 200px and four lines; PS2 rows fit within 258px and five lines.
  The PS2 equipped-name layout already uses separate rows and is retained.
- Retained v0.4.34's battle-banner artwork and the earlier Parts crash fix.
  Regenerated both native v0.4.35 footers. Local builds only; no release
  requested. Fresh in-game visual checks remain pending.

## PSP / PS2 v0.4.34 — 2026-10-14 (local battle-banner correction)

- Translated the separate native battle HUD captions to Assist Attack and
  Simul. Attack (Simultaneous Attack) on both platforms. Both use readable
  13px outlined lettering within their original 84x24 fields.
- Preserved the existing palettes and every other atlas pixel. The earlier
  translated map banners did not cover these battle-animation captions.
- Added the guarded artwork correction to full PSP and PS2 builds. Local
  candidates retain all v0.4.33 game data and regenerate both native title
  screens with v0.4.34 and github.com/retro-trans.
- Verified complete output hashes, native caption readback, unchanged disc
  layouts and PS2 directory views. Fresh in-game display remains pending;
  no GitHub release requested. See `docs/battle_banners.md`.

## PSP / PS2 v0.4.33 — 2026-10-13

- Restored 1,705 English battle quotes from the v0.4.1 source snapshot in
  batches 16, 17, 22, 25 and 26. Their English fields were removed during the
  v0.4.29 source preparation; later full PSP builds retained Japanese instead.
- Confirmed the two reported Albero/Hugo quotes are Japanese at all 16 native
  references each in the PSP v0.4.32 ISO. PS2 v0.4.32 retains English at all
  16 references each because its refresh preserved the earlier battle data.
- Kept restored text consistent with the user's Est, Bryst, Hau Dragon and
  Mu terminology. Source coverage is now 10,227 / 10,227 battle quotes.
- Battle builds and verification reject missing English; status counts
  translated text rather than metadata rows. Release verification now checks
  the PSP ISO's complete native battle quote readback against English sources.
- Corrected two additional battle references to Tekkoryu to use Hau Dragon.
  PS2 battle refresh now checks all original quote references rather than a
  single screenshot correction, preserving its animation data and native IDs.
- Source export refuses to overwrite existing English rows with metadata-only
  rows. The historical source audit found no other lost English rows among the
  38 changed English JSON files shared with the v0.4.1 source snapshot.
- Made PS2 title-footer assembly deterministic after PSP artwork rendering,
  fixing a combined-verifier false failure without changing the built footer.
- Verified native battle line-break markers separately from story-text markers;
  the PS2 caption refresh preserves the native slash format.
- Rebuild and publication requested by the user. New full and v0.4.32 upgrade
  patches use v0.4.33 native title footers for both platforms.
- Published [v0.4.33](https://github.com/retro-trans/SRW-MX-Portable/releases/tag/v0.4.33).
  All 103,600 native battle-caption references and all four patch round trips
  pass. All 14 uploaded asset sizes and SHA256 digests match local artifacts.
  Retro Trans Tools catalog workflow 38384738042 succeeded; both originals,
  direct v0.4.32 upgrades and older verified upgrade chains reach v0.4.33.
  Fresh playthrough, physical-console and live Parts equip/exit remain pending.

## PSP / PS2 v0.4.32 — 2026-10-13

- Rebuilt the PSP campaign and refreshed all PS2 story blocks with completed
  proofreading and screenshot follow-ups, including Hau Dragon terminology,
  Saburota, Saiga, Burai, Ritsu and the shared Quattro attack quote.
- Included the PSP Parts-menu name-buffer fix and consistent lettering for
  every chapter-title copy. Both native title screens identify v0.4.32.
- Preserved the PS2's extra scenarios, previous menu fixes, gameplay records
  and event commands. Updated library descriptions and battle captions;
  changed dialogue receives native PS2 line breaks. Three source-checked
  shorter phrasings accommodate its font and maximum editable nickname length.
- Added the translated startup warning to the full PSP builder, preventing
  its loss during rebuilds. Source, artifact and native execution checks are
  recorded separately from pending fresh GUI/playthrough and hardware tests.
- Release requested by the user. Packages contain bare full and v0.4.29
  upgrade patches for both platforms, a Retro Trans Tools manifest,
  checksums, validation, font license and the proofreading HTML reports.

- Published [v0.4.32](https://github.com/retro-trans/SRW-MX-Portable/releases/tag/v0.4.32).
  All four full/upgrade patches pass complete round trips. All 14 uploaded
  asset sizes and GitHub SHA256 digests match the verified local artifacts.
  Live Retro Trans Tools catalog validation passes for both originals, direct
  v0.4.29 upgrades and v0.4.12 upgrade chains; catalog workflow 38295376828
  completed successfully.

## Dialogue screenshot proofreading — 2026-10-12 (source only)

- Checked all five reported lines against their Japanese source and context.
  Made Saiga's revenge/mask imagery natural, changed the shared Quattro quote
  to "Come on, hit!", and accepted "the man I hate" in Ritsu's line.
- Burai's strategic-timing line was already corrected in current proofreading
  inputs. Retained Leina's accurate insult and childish "So there!!" retort.
- Both story entries have guarded reassembly overrides; chapter checks, PSP
  and PS2 font limits, and all 407 quotes in the affected battle batch pass.
  Updated the cumulative campaign HTML and added a five-screenshot report.
  Existing ISO images remain unchanged; both platform builders use these inputs.

## Local PSP v0.4.31 — 2026-10-12

- Reproduced the FA Hyaku Shiki Kai Parts-menu buffer overflow using the
  supplied 21-clear save: its full name needs 53 bytes in a 52-byte allocation,
  corrupting the adjacent menu pointer. Redirected the name to an existing
  256-byte temporary buffer, preserving the full name and equipment logic.
- Native original/fixed copy regression reproduces the pointer corruption and
  verifies the fix. Actual ISO preservation and exact v0.4.31 title-footer checks
  pass; fresh boot confirms the footer and loaded patch. The user stopped the
  final in-game equip/exit check; it remains pending. Original save is unchanged.
- Local candidate over v0.4.30; no release requested. Later campaign
  proofreading and screenshot dialogue changes are excluded from this ISO.

## Local PSP / PS2 v0.4.30 — 2026-10-12

- Removed the chapter-card exemption for artwork already written in English.
  Every title now uses the same renderer, including duplicate and gallery
  copies. Corrected the capitalization of Strange Bait.
- Redrew the remaining 39 PSP copies (13 designs) and 42 PS2 copies
  (14 designs). Actual ISO audits cover all 205 PSP and 200 PS2 atlases;
  palettes, chapter numbers, backgrounds and other disc bytes are preserved.
- Regenerated and verified the exact native v0.4.30 version/credit on both
  platforms. All 42 PS2 footer execution cases pass.
- These are local candidates over v0.4.29. No release was requested.
  The PSP live Chapter 20 transition test was stopped by the user; full
  playthrough and physical-console testing remain pending. Later campaign
  proofreading and Hau Dragon source changes remain excluded.

## PSP / PS2 v0.4.29 release — 2026-10-11

- Published the shared public version requested by the user: bare full patches
  and upgrades from the exact published v0.4.12 image for each platform.
- PSP uses the verified 0.4.29 candidate. PS2 advances its 0.4.26 candidate to
  the shared version and shortens the rename caption to Name. Its native title
  version/credit is now visibly verified after a fresh boot at native resolution.
- Native ISO footer checks, PS2 renderer checks and complete patch round trips
  verify both outputs. Packaging includes a Retro Trans Tools manifest, output
  identities, checksums, validation and scoped emulator-test evidence.
- Includes the accumulated interface/name/layout fixes since v0.4.12. Later
  whole-campaign proofreading, Saburota and Hau Dragon source edits await a
  full rebuild and are excluded. Full playthrough and physical tests remain pending.
- Historical platform-specific test versions and their verification records
  remain unchanged. Publication details are recorded in the release validation.
- Release: https://github.com/retro-trans/SRW-MX-Portable/releases/tag/v0.4.29.
  All 12 uploaded assets match their local files and GitHub digests. Live Retro
  Trans Tools routes cover both originals and v0.4.12 inputs, plus earlier PSP
  upgrades. Thirty-two release/catalog regression tests pass. Corrected the
  canonical checksum list after the initial refresh rejected auxiliary entries;
  the versioned list covers all downloads. Patch and manifest bytes are unchanged.

## Local PSP 0.4.29 — 2026-10-11

- Returned the two-line credit/version to the bottom right and removed the
  dark panel, as requested. Retained larger 14px white outlined text. Restored
  the temporary upper-left panel area to original transparent pixels.
- Fresh-booted the actual candidate with texture replacement disabled.
  Native 480×272 title-menu readback shows `v0.4.29` and the credit above the
  menu. The complete loaded title texture matches the ISO.
- Preserved all disc bytes outside declared footer areas, the palette, logo
  artwork outside the new text area, and the 0.4.28 Name caption. Verified
  version regeneration, idempotence and rejection of unknown title artwork.
- Recorded the user's bottom-right/no-panel preference in AGENTS.md. Local
  footer-only candidate over 0.4.28; no release requested. Later campaign
  proofreading remains source-only.

## Local PSP 0.4.28 — 2026-10-11

- Shortened the rename-screen caption from **Squad Name** to **Name**, as
  requested, removing its overlap with Magnet X. Updated the shared UI source
  and its English-only copy so future PSP/PS2 builds use the same caption.
- Built a local PSP candidate over 0.4.27. Only the two existing terminated
  caption allocations and the exact `v0.4.28` title-footer pixels change;
  pointers, file positions/sizes, scene commands and all other disc bytes pass
  preservation checks.
- Fresh-booted the candidate with a separate copy of the supplied save and
  verified the native rename screen: Name and Magnet X have a visible gap.
  The save copy remains byte-identical to the incoming fixture. Evidence is
  in `work/ui/psp/squad_name_0.4.28` and the two
  `psp_squad_name_label_0.4.28_*` records in `work/output`.
- No PS2 candidate or release created for this caption change. Later campaign
  proofreading remains source-only.

## Local PSP 0.4.27 — 2026-10-11

- Increased the native title credit/version from 10px to 14px and moved both
  lines to an opaque dark panel in the upper-left clear sky. The old footer
  area is restored to its original transparency; logo artwork is preserved.
- Fresh-booted the actual ISO in an isolated PPSSPP profile with texture
  replacement disabled. Both lines are readable at native 480×272 and clear
  of the title menu. The complete loaded title texture matches the ISO.
- Verified exact `v0.4.27`, palette preservation, unchanged disc bytes outside
  the two declared footer areas, idempotence and future version regeneration.
  Records: `psp_title_footer_0.4.27_verification.json` and
  `psp_title_footer_0.4.27_runtime.json` in `work/output`.
- Footer-only local build over 0.4.25; later story proofreading remains
  source-only. No release requested.

## Local PS2 0.4.26 title-footer correction — 2026-10-11

- Reproduced the missing footer in a fresh native PS2 0.4.25 title menu.
  IM background #141 is not the animated live title rendering path; earlier
  PS2 bitmap readback did not establish title visibility.
- Added a native title draw callback with private font context, right-aligned
  version and `github.com/retro-trans`, gated to title/menu states. The local
  0.4.26 candidate builder removes the registered footer from the unused static
  background and preserves unrelated game files and ISO9660/UDF agreement.
- Updated footer readback and build integration for the native PS2 renderer.
  Candidate construction and disc checks passed, as did 42 title-state/phase
  execution cases. Computer use was stopped by
  the user's Escape key before live 0.4.26 title verification; visual placement
  remains pending. The owned emulator was stopped; normal instances untouched.
- No release requested. Later story proofreading remains source-only.

## Local PSP and PS2 0.4.25 — 2026-10-11

- Set the native default squad name to **Magnet X**, replacing Magnate Ten.
  The new default is eight characters including its space, fitting the native
  squad-name limit. Existing saved names and the dynamic `#部隊名` dialogue
  substitution are preserved.
- Updated the shared boot-UI translation and recorded the explicit user
  terminology choice in the glossary. Local incremental candidates change
  only the terminated default-name text allocations and exact version footer:
  two executable copies on PSP and one on PS2. Scene commands, pointers,
  file sizes/positions and all other disc bytes pass preservation checks.
- Copied the four files from `incoming/ULJS000410002` into the regular PPSSPP
  savedata directory and verified identical hashes. The destination slot did
  not previously exist; other saves are unchanged.
- Fresh-booted PSP 0.4.25 in an owned test profile with a separate save copy,
  cheats/plugins/texture replacement disabled. The game loaded the supplied
  save, reached the naming scene, displayed Magnet X as the initial value and
  Reset value, and rendered Ruri's line as "Let's call it Magnet X."
- Local default-name candidates over 0.4.24; later campaign proofreading and
  the Hau Dragon source follow-up still await a full story rebuild. No release
  requested. PS2 disc checks pass; PS2 in-game naming has not been retested.

## Local PSP and PS2 0.4.24 — 2026-10-11

- Corrected every remaining whole-word Esto surname in both current game
  images to Est: two occurrences per platform. Existing corrected Albero
  text is retained. Updated the native title footer to `v0.4.24` while keeping
  the retro-trans credit.
- Corrected 16 active translation/glossary input files, including contributor
  packets and an exact context-override baseline that could restore the older
  surname. Added Albero Esto and Folia Esto to the name checker, and recorded
  the Est surname policy in the glossary decisions. Audit records retain their
  historical before-text and reference URLs.
- Verified that all 22 current assembled dialogue rows naming Albero or Folia
  reproduce from contributor packets and guarded overrides. All chapter
  context fingerprints remain valid; the proofread dialogue already used Est.
- Local candidates are incremental surname fixes over 0.4.23, with exact
  version footers. Later source-only campaign proofreading and the Hau Dragon
  follow-up still need a full story rebuild. No release requested.
- Verification records: `psp_est_0.4.24_verification.json` and
  `ps2_est_0.4.24_verification.json` in `work/output`. They check no remaining
  Esto game strings, every scene command/string pointer, native title pixels,
  file positions/sizes and unchanged disc bytes outside the declared edits.
  Affected story playthrough has not been repeated.

## Hau Dragon screenshot follow-up — 2026-10-11

- Standardized 54 current dialogue entries across 16 chapters and seven
  encyclopedia entries to Hau Dragon. Three explicit dual-name lines retain
  the literal Iron Dragon alias. Updated the glossary with the user's reason.
- Reviewed Chapter 18, Prospector entry 1201 against the source. It is a
  cumulative list of seven enemies. Replaced Tekkoryu and its unspoken gloss
  with Hau Dragon, used the Mu, and changed Then to Plus to avoid implying a
  sequence of events.
- Preserved every word in the terminology-only dialogue changes and saved
  exact English line breaks that fit both fonts. The shared PSP/PS2 story
  loader reads these layouts. All 54 source entries pass both width limits;
  all 53 matching PS2 sources receive the same text. One Chapter 56 entry has
  no PS2 source counterpart. Guarded contributor reassembly and metadata
  preservation checks pass for all 16 chapters.
- Updated both cumulative proofreading reports, preserving earlier review
  history. The full report now contains 847 corrections at 912 occurrences.
  This is a source follow-up: existing 0.4.23 ISOs were not rebuilt.

## Local PSP and PS2 0.4.23 — 2026-10-10

- Added the SRW Z3-style two-line title credit: `v0.4.23` and
  `github.com/retro-trans`. Kept it above MX's title-menu rows.
- PSP edits its actual OPWND title-logo texture; PS2 edits its native IM
  title background. Existing palettes, logo pixels outside the footer,
  animation commands and all unrelated disc bytes are preserved.
- Added parameterized native footer rendering to the main PSP/PS2 builders
  and PS2 compact packager. Incremental builders have a reusable stamping
  helper. Release packaging verifies the actual disc footer from 0.4.23 onward.
- Saved the requirement in AGENTS.md: update and verify the exact visible
  version every time a build is created, including incremental candidates.
- Built local candidates over 0.4.22. Native asset readback and whole-disc
  preservation checks pass; regression checks reject changed palettes,
  unknown outside artwork and text overflow. No release requested.
- Fresh-boot PSP verification matches the complete title texture in game
  memory and confirms the visible footer clears the menu rows. Texture
  replacement is disabled. PS2 in-game placement remains pending.
- These candidates contain only the footer addition over 0.4.22. The later
  source-only proofreading, including the Chapter 17 follow-up, is still
  awaiting a story rebuild.


## Chapter 17 proofreading follow-up — 2026-10-10

- The screenshot check identified an awkward line that the original
  proofreading pass left unchanged. The earlier chat response proposed a
  correction but did not apply it.
- Applied Saburota's line as: "Sometimes we get a raw deal behind Commander
  Misumaru's back." The original describes unfair treatment outside the
  commander's oversight, broader than merely giving someone the cold shoulder.
- Updated the current chapter source, English-only copy, guarded context
  override and review fingerprint. Recorded the explanation in
  `work/translation/en/script/screenshot_proofread_followups.en.json` and the
  cumulative Chapter 1–30 and through-end HTML reports.
- The whole chapter passes source checks; independent row reassembly and
  both platform font widths pass. This is part of the source proofreading
  effort. No ISO rebuild or release; local 0.4.22 still has the earlier wording.

## Local PSP and PS2 0.4.22 — 2026-10-10

- Translated both Will labels in the separate native battle HUD atlas.
- Translated the weapon accuracy debuff icon to WP and the other five
  matching status tiles to ST, MB, AR, DS and MV, following the existing
  menu/help abbreviations. Tiny letters use sharp bitmap glyphs.
- Translated the white/blue battle-animation action caption to Defend.
- Applied matching native image edits to both PSP and PS2. Frames, HP/EN
  bars, shield/numeric artwork, palettes, dialogue and animation data are
  preserved. The previous AT Field caption remains intact.
- Added the correction to both full-build paths and created incremental
  local candidates over 0.4.21. No release requested. Extracted previews
  are inspected; in-game visual confirmation remains pending.
- Details and verification: `docs/battle_hud_0.4.22.md`.

## Local PSP and PS2 0.4.21 — 2026-10-10

- Corrected Briest to Bryst in unit names, library text, campaign dialogue
  and battle quotes. Recorded the explicit user override of Akurasu's spelling.
- Standardized the RahXephon faction's English spelling to Mu, including
  the Dr. Inoue line. The article remains lowercase within a sentence.
- Checked Bahbem's decoy line against its Japanese source and replaced it
  with: "They're ideal for stalling... No, as decoys to draw our attention
  and lure the enemy." The source means attract, rather than draw out.
- Checked Rom's refusal to introduce himself. "I have no name to give the
  likes of you!!" preserves the contemptuous refusal and remains unchanged.
- Redrew all three native Chapter 16 title copies on each platform as
  "Blue Meets White", using uniform lettering. Kept chapter digits, logo,
  palettes, animation and all pixels outside the title rectangle.
- Updated current translation inputs and review fingerprints. Cumulative
  proofreading reports accept documented later corrections while preserving
  the frozen review decisions and their original final wording.
- Local incremental builds from 0.4.20; the broader source proofreading
  remains outside these ISOs. No release requested. Details and validation:
  `docs/screenshot_review_0.4.21.md`.

## Local PSP and PS2 0.4.20 — 2026-10-10

- Translated the native startup health-warning artwork on both editions,
  retaining all five paragraphs and the PSP/PS2 differences in the original.
  PS2 mentions a well-lit room and TV screen; PSP mentions the LCD screen.
- Centered readable English lines using the project's font, preserving the
  palettes, dimensions, loading code, copyright artwork and all unrelated
  disc bytes. Only the warning image pixels change.
- Based on local PS2 0.4.19 and PSP 0.4.18. Option and save/load screens are
  outside this change. This supersedes the earlier request to retain the
  Japanese warning. Details and verification: `docs/startup_warning.md`.
- Full disc-byte preservation and per-file readback checks pass on both
  builds; PS2 ISO9660/UDF readback agrees. Extracted English artwork matches
  the inspected previews exactly, with no clipped lines.
- Local builds only; in-game visual confirmation pending. Campaign
  proofreading is not included in these incremental ISOs. No release created.

## Campaign proofreading through the end — 2026-10-09

- Completed all routes from Chapter 31 through the finale and epilogue,
  including hidden/unused scenes and closing/save messages: 21,257 assembled
  entries and 17,135 distinct review entries.
- Applied 633 new corrections at 658 occurrences for meaning, tactical
  conditions, idioms, terms, natural English, thoughts and punctuation spacing.
  Source metadata and existing uncertainty annotations are preserved.
- Extended the cumulative HTML to explain all 804 corrections at 869
  occurrences: `work/output/chapters01_end_proofread.html`.
  Coverage is 42,281 assembled entries / 33,070 distinct entries.
- All 235 remaining final packets validate. Preserved 12 older approved
  George De Sand / Albero Est / Black Selena fixes in their final inputs.
  All 28 remaining groups reassemble with identical text and review fingerprints.
  Desktop/mobile report checks pass, including all 58 scene filters and print.
  Details: `docs/chapters31_end_proofread.md`.
- Source-only work; no new ISO, patch, build version, commit or release.

## Chapters 15–30 proofreading — 2026-10-09

- Completed every applicable route through Chapter 30: 11,258 assembled
  entries, including 8,140 newly reviewed distinct entries and exact reuse
  of prior completed reviews. Applied 58 new corrections at 59 occurrences.
- Corrected meaning, tactical subjects, idioms, ranks, terminology and a
  destination objective; preserved source metadata and uncertainty notes.
- Added the cumulative Chapters 1–30 HTML report explaining 171 corrections
  at 211 occurrences: `work/output/chapters01_30_proofread.html`.
- All 241 current final packets validate; all 30 reviewed chapter assemblies
  reproduce exactly. Retained 12 older approved name fixes in final inputs.
  Desktop/mobile report checks pass. Details: `docs/chapters15_30_proofread.md`.
- Source-only work; no new ISO, build version, commit or release.

## Chapters 1–14 proofreading — 2026-10-09

- Reviewed all 9,766 entries across all routes against the Japanese source;
  7,745 distinct entries after exact deduplication. Applied 91 distinct
  corrections at 130 entry occurrences for meaning, natural English and
  consistent ranks/titles.
- Updated current full campaign sources, scoped context overrides, review
  fingerprints and commit-safe copies. All source-format checks pass.
  Final packets retain six previously approved name/dialogue/objective fixes.
- Added a searchable standalone HTML report showing every before/after,
  reason and chapter location:
  `work/output/chapters01_14_proofread.html`. Details:
  `docs/chapters01_14_proofread.md`.
- Source-only work; no new ISO, build version or release.

## Chapter 15 Super route proofreading — 2026-10-09

- Compared all 677 applicable rows with the Japanese source and corrected
  22 dialogue lines for accuracy and natural English, including the rescue
  transmission, group escape and Giganos debrief.
- Confirmed the victory/defeat conditions, including Rom's boarding exemption.
  All 1,039 assembled rows and 865 fresh packet rows pass translation checks;
  every corrected line fits the native PSP dialogue limit.
- Updated current final translation inputs and review records. Earth-route
  text and historical drafts are unchanged. Source-only work; no ISO or release.
  Details: `docs/chapter15_proofread.md`.

## Local PS2 0.4.19 — 2026-10-08

- Translated the PS2 Option menu entries (**Robot Library**, **Character
  Library**), the save/load list (title, Free / Hero / Clears / Date headers,
  Clear Data / No data / Corrupt data / Not enough space slot labels) and the
  memory-card (PS2) dialogs for scenario save/load, system-data save,
  Continue and New Game: 79 strings in total.
- The four slot labels were copied inline with fixed Japanese byte counts;
  those blocks now call the game's own strcpy into the same 256-byte stack
  buffer. All other references are repointed pointer words and literal pairs.
- Only the executable changes; it is the last file on the disc and grows in
  place. ISO9660 and UDF readback match for all 37 files. Based on 0.4.18.
- The boot health-warning screen is an image and was left in Japanese at the
  user's request. Not yet checked in game; no release was requested.

## Local PSP and PS2 0.4.18 — 2026-10-07

- Corrected Black Sarana / Black Sarena to the requested **Black Selena**,
  including the high-maneuver form, unit stats, Robot Library descriptions,
  related story dialogue and the associated music title.
- Updated current translation inputs and recorded the Akurasu spelling
  override. The replacement is narrower in both native fonts and retains
  existing text pointers, line breaks, allocations and disc layout.
- Builds are based on 0.4.17 and retain Albero Est and all prior fixes.
  Public releases remain 0.4.12; no release was requested.

## Local PSP and PS2 0.4.17 — 2026-10-07

- Corrected Albero Esto to the user-requested **Albero Est** in both versions,
  including full-name tables, story dialogue and battle dialogue.
- Updated current translation inputs and recorded the spelling decision.
- Shortened existing terminated text allocations without changing script
  commands, pointers, line breaks, executable instructions, textures or disc
  layout. All prior 0.4.16 fixes are retained. Public releases remain 0.4.12.

## PSP and PS2 0.4.16 — 2026-10-07 (local AT Field caption)

- Translated the white battle-animation `A.T.フィールド` caption to
  `AT Field` on both platforms, matching the refreshed Akurasu glossary.
- Located its separate shared HUD atlas: PSP uses a 512×512 image and
  PS2 a 1024×256 image. Both native palettes, draw positions and adjacent
  labels remain intact. English keeps the white body and blue shadow.
- Only 24 rows of 112 caption pixels change in each STATIC resource.
  Whole-disc preservation and resource readback checks cover both images;
  PS2 also receives independent UDF readback. Decoded previews are checked.
- Isolated PSP fresh boot verifies the complete modified atlas loaded into
  game RAM. Actual field activation and physical console tests are pending.
- Full-build tools retain the correction. Local images use the same version:
  `work/output/SRWMX_EN_0.4.16.iso` and
  `work/output/SRWMX_PS2_EN_0.4.16.iso`. Prior images are preserved.
  See `docs/at_field_0.4.16.md` and the per-platform verification JSON files.
  No release requested; public PSP/PS2 versions remain 0.4.12.


## PSP 0.4.14 — 2026-10-07 (local dialogue/name review)

- Applied the user's `George De Sand` spelling in the full-name table and
  all five current story lines. Recorded the explicit override of Akurasu's
  joined surname; current glossary, library and battle metadata agree.
- Checked Karl's Moon/high-command corruption line against its original:
  the translation is accurate and remains unchanged.
- Made Rockfell's line idiomatic: `Damn Taiha... He's gotten full of himself
  just because he's Yuratei's favorite...`. The original accuses Taiha of
  conceit due to Yuratei's special favor/affection; prior meaning is retained.
- Confirmed all 80 Sound Select titles were translated since 0.4.11; replaced
  the two long romanized G Gundam titles with compact English translations:
  `Burning Spirit - Defying Fate` and `A Serene Mind, A Blazing Palm`.
- Six story slots, all 203 script command/string tables, the three changed
  name-table entries, and every other STATIC byte pass independent checks.
  The existing 3,834 overflow pointers are preserved. All 80 music titles,
  five menu wrappers, Spirit Cost, Level Up and narration regressions pass.
- All 32 disc files pass readback. Fresh boot verifies 3,837 relocated text
  pointers and all three getters. Sound Select visually displays the new
  serene-mind title correctly in the actual emulator. Story playthrough and
  physical PSP tests remain pending. See `docs/psp_text_0.4.14.md`.
- Local image: `work/output/SRWMX_EN_0.4.14.iso`, 1,318,922,240 bytes.
  SHA-256: `15f32a409041b218068b0b026d32212a286eeb184e5e948b82d2070e979d9826`.
  No release requested; public PSP/PS2 versions remain 0.4.12.

## PSP 0.4.13 — 2026-10-07 (local screenshot corrections)

- Redrew all three Chapter 11 `do justice to` title atlases with uniform,
  centered English lettering; preserved palettes and non-title artwork.
- Fixed Spirit Search footer name/cost/bracket spacing in all six cells,
  including the unavailable branch's inconsistent row/column strides.
  All 99 native drawing/width cases pass.
- Corrected both Zeorymer defeat conditions to describe the allied unit
  being shot down, rather than instructing the player to shoot it down.
  Script commands, other strings and sector budgets are preserved.
- Confirmed Chapter 7's short title `King of Hades: "Heaven"` is correct.
- Verified that the Level Up buffer fix already present since 0.4.10 passes
  both native formatting and window drawing in 0.4.12 and 0.4.13. The user
  clarified that the supplied screenshots can include older versions.
- All 32 disc files pass readback, 1,763 BOOT string references and 1,580
  names resolve correctly, and the narration regression passes. An isolated
  fresh boot verifies all new instructions and the Level Up buffer/stride.
  Actual battle-screen visual acceptance and physical PSP tests are pending.
- Local ISO: `work/output/SRWMX_EN_0.4.13.iso`, 1,317,414,912 bytes.
  SHA-256: `e30101fef36588b70f0142345677382bb9238300e23aca16324d2080d4022d19`.
  See `docs/psp_ui_0.4.13.md`. No release requested; public versions stay 0.4.12.

## PS2 0.4.15 — 2026-10-07 (local library layout)

- Translated the character and robot library headings on all twelve native
  list/detail drawing paths. The previous generic text transfer missed them.
- Rewrapped all 512 reviewed character/robot descriptions using the native
  PS2 font, with a 560-pixel line limit and 128-byte expanded row limit.
  Wording and editable nickname placeholders are preserved. Native checks
  reproduce 3,059 formerly overwide rows and 3,020 over-capacity rows.
- Aligned nickname, voice actor and series values in the character detail
  screen at x=104 relative to the panel. Long values fit within 302 pixels
  before the portrait; each draw restores the original font context.
- Reused only obsolete library sentence storage. FIX00 is 517,304 bytes,
  24 bytes smaller than 0.4.14; the native fixed resource heap does not grow.
  The extended executable ends at 0x7d8980, below STATIC at 0x800000.
- All 4,708 library lines pass native width, buffer, sentence-getter and
  page-index checks. Twelve heading paths, 103 metadata draws and the font
  checks pass. Eight earlier regression suites pass on current code, with
  historical byte comparisons normalized only after the independent library
  preservation proof. AI, status icons, AT/CT, favorites, both balance modes,
  narration and campaign assets are preserved.
- Local candidate: `work/output/SRWMX_PS2_EN_0.4.15.iso`. In-game library
  visual acceptance and physical PS2 validation remain pending. No release
  was requested; public PSP/PS2 releases remain 0.4.12.
- All 37 disc files pass ISO9660/UDF readback. Only FIX00 and the executable
  differ from 0.4.14. A fresh boot in the isolated emulator loads the exact
  801,080-byte text segment, all 28 library code/data words and the complete
  517,304-byte FIX00 database without opcode or TLB warnings. Image size:
  4,663,291,904 bytes. SHA-256:
  `c4fbc932b67a04088c6bbd6213c9aa008bea42fef733b56b39b4ff388aa82676`.
- Added an EE instruction-subset check for the new value-fitting wrapper;
  it uses the native `CVT.W.S` conversion. The unpublished candidate was
  corrected and reverified before delivery.

## PS2 0.4.14 — 2026-10-07 (local battle labels)

- Shortened the generic Artificial Intelligence pilot name to `AI` in the PS2
  name table. All existing name IDs and numeric pilot records are preserved.
- Corrected status-icon mapping: ST (pilot stats), WP (weapon hit), MB
  (mobility), AR (armor), DS (cannot act), HP and MV (movement). The PSP mapping
  had shifted several PS2 icons, omitted DS/MV and overwritten the native HP.
- Redrew the six translated status labels inside the native 21-pixel frames;
  restored original HP pixels. Native palettes, headers, texture padding,
  draw coordinates and status logic are unchanged. Full rebuilds use the same
  corrected mapping and bounds.
- Verified that both AT/CT badges already contain the complete 24-pixel frame
  correction from 0.1.17 in local 0.4.13. Their corrected pixels remain exact in
  0.4.14; the supplied screenshot resembles the earlier overlarge assets.
- Nine regression suites pass, including native forecast label draws, both
  balance modes, three favorites, narration and campaign resource checks.
  The executable is byte-identical to 0.4.13; changes are confined to one name
  storage slot and seven WND status-icon payloads.
- Local output: `work/output/SRWMX_PS2_EN_0.4.14.iso`. No release was requested
  or published. See `docs/ps2_battle_labels.md` for validation scope and evidence.
- Final ISO9660 and UDF verification passes for all 37 disc files; only
  FIX00.DAT and WND.BIN differ from 0.4.13. Full graphics rebuild matches the
  incremental correction exactly. SHA-256:
  `373c8b2cdf62d2c74cb8cbdb7935049204770dd4b801a86c422697e1a98a6228`.

## PS2 0.4.13 — 2026-10-07 (local narration fix)

- Fixed opening and ending narration being clipped at the right edge. The PS2
  crawl had been wrapped using PSP font widths; it now uses the packaged PS2
  font's native advances, with a 560-pixel line limit at the existing 24-pixel
  font size. Wording, editable-name placeholders, commands and timing remain
  unchanged.
- Native execution verifies all 56 corrected lines, including maximum-length
  protagonist nicknames. Opening has 30 lines (maximum 557 pixels); ending has
  26 (maximum 558). The prior image reproduces 33 overwide lines.
- All eight regression suites pass, including both balance modes, three
  favorites, save fields, translated UI and campaign resource checks. All 37
  disc files verify in ISO9660 and UDF; only the executable changes from public
  PS2 0.4.12 (historical test build 0.1.18).
- Local image: `work/output/SRWMX_PS2_EN_0.4.13.iso`. PSP remains at 0.4.12.
  No GitHub release was created. Evidence and reproduction steps:
  `docs/ps2_narration.md`.

## v0.4.12 packaging update — 2026-10-06

- Replaced the PS2 ZIP with the bare `SRWMX-PS2-English-v0.4.12.xdelta`,
  as requested. Patch bytes and both platform outputs are unchanged.
- Extended the shared manifest and round-trip validation to include the PS2
  edition. Added per-patch platform/name support in Retro Trans Tools; 42
  catalog, builder, release and multi-file regression tests pass. Existing PSP
  routes remain unchanged, and the new PS2 edition has its own exact hashes.
- Updated download instructions and checksums; PS2 uses Apply xdelta directly.
- Published the bare patch, removed the ZIP, verified all 11 downloaded assets
  and their public digests, and confirmed the live catalog's PS2 platform/route
  and unchanged PSP routes. Retro Trans checks and catalog refresh both pass.

## Shared PSP / PS2 v0.4.12 — 2026-10-06 (public release)

- Published [v0.4.12](https://github.com/retro-trans/SRW-MX-Portable/releases/tag/v0.4.12)
  for both platforms. All 11 downloads match their uploaded SHA-256 digests;
  downloaded PS2 Apply xdelta output matches the final test image. The scoped
  Retro Trans catalog workflow passed and live PSP routes from original,
  0.4.1 and 0.4.9 reach 0.4.12. Evidence: `docs/releases/v0.4.12_validation.json`.

- User authorized publication of both platforms with the PSP version number.
  PSP 0.4.12 and the final PS2 0.1.18 image are packaged as public v0.4.12;
  historical PS2 test labels remain in their original reports.
- Added platform-aware release packaging. PSP provides original-source and
  published 0.4.9 upgrade patches for the Retro Trans Automatic catalog. PS2
  provides a separate ZIP with its own Retro Trans manifest, validation and
  patch for Apply xdelta. Both formats require exact source/output hashes.
- Release notes document cumulative changes, application steps and remaining
  visual, memory-card and complete-campaign playtesting checks.
- PS2 release encoding uses a sliding source window for the retained original
  disc layout, avoiding an oversized full-window delta. Patch application still
  verifies the complete output image against the same final test-build hash.


## PS2 0.1.18 — 2026-10-06 (three favorite series)

- Added three distinct favorite-series choices to New Game setup in both
  PS2 – Original and PSP – Harder modes, as requested. The selector shows a
  counter, all three titles and controls. Confirm toggles a choice; Cancel
  undoes the last pick. The third choice opens the existing Yes/No flow.
- All three series use the native EXP and upgrade-limit bonuses and existing
  saved bitset. Save sizes, checksums and balance persistence are unchanged.
  Old saves retain their existing favorites; New Game Plus retains its union.
- Native tests pass for all 1,632 triple/mode combinations, 29,376 membership
  checks, 1,632 save-field round trips, 18 EXP and 270 upgrade-limit cases,
  both confirmation branches, undo/toggle/reset and bounded text rendering.
- Prior campaign/font/balance/UI regressions pass. Only the executable changes
  from 0.1.17. Local build only; no release. Visual menu and actual memory-card
  reload testing remain pending because desktop automation denied input.
- ISO: `work/output/SRWMX_PS2_EN_0.1.18.iso`, 4,663,269,376 bytes. SHA-256:
  `10d491a0ce7331ecaf94270f5112c375276f0a987c1150e104fd22a67833dbdf`. All 37 disc-file readbacks pass.
- Final fresh-boot PCSX2 readback matches the native segment and all 199
  hook/reference checks at 4x, with no unknown-opcode or TLB warnings.

## PSP 0.4.12 — 2026-10-06 (thought dialogue spacing)

- Added a space between speaker names and opening parentheses in 1,173
  thought dialogue lines, including the reported Daisuke line. All 1,176
  thought rows now have exactly one separator; three already had it.
- The shared dialogue formatter applies the rule to future builds. Ordinary
  dialogue quotes and anonymous parentheses retain their existing formatting.
- Readback of all 203 scripts confirms exact space insertions, unchanged
  wording, line breaks, string counts and commands. All affected rows fit;
  maximum width is 345 px within the 352 px dialogue limit. No blocks grow.
- Only MAP_ADD.BIN changes from 0.4.11; the other 31 disc files match it.
  Local ISO: `work/output/SRWMX_EN_0.4.12.iso` (1,317,414,912 bytes), SHA-256
  `80f9d24f682884059742c89b0e60ab3a53f611ee384e0cb46b068b4478d9acae`.
  No GitHub release has been created.

## PSP 0.4.11 — 2026-10-06 (local menu alignment and music titles)

- Centered Change name / Keep name in Hero Setup, Partner Setup and Rename
  Unit using the actual English font width and the native choice panel.
- Centered the four Options entries and the Sound Select / Demo Select rows
  using native VWF measurement. Selection, styles and vertical spacing remain
  unchanged; pilot field labels retain their original positions.
- Added 80 music titles using the refreshed Akurasu MX BGM list. Covers the
  reported Japanese rows and later unlocked tracks; the two long G Gundam
  titles use Akurasu's shorter romanized names.
- Fresh-boot PPSSPP visual checks pass for all affected screens. Controlled
  in-memory list fixtures additionally display the user's nine music rows and
  all three demo entries; no unlock flags or savedata are changed.
- Native VWF/wrapper execution checks pass for every title (maximum 413 px
  in the 427 px music text area). Prior Level Up and narration regressions
  still pass. All 1,763 BOOT references and 1,580 English names read back.
  All 32 ISO file checks pass; only BOOT, EBOOT and STATIC2 change from 0.4.10.
- Local ISO: `work/output/SRWMX_EN_0.4.11.iso`, 1,317,414,912 bytes.
  SHA-256 `50e6440438778cc6da32d963c9500e0b4265afb6142bdc360913b55081600f58`.
  No GitHub release has been created.

## PSP 0.4.10 — 2026-10-06 (local Level Up and narration fixes)

- Moved the post-battle Level Up skill strings from six 32-byte rows to six
  256-byte rows. Full names and level suffixes no longer overwrite adjacent
  rows; skill values, learning flags and the renderer are preserved.
- Wrapped opening and ending narration against the native 128-byte row
  capacity as well as the screen width. Wording and record timing remain
  unchanged. Opening uses 26 lines; ending uses 21; each is at most 127 bytes
  including its end marker.
- Native copy/row-building regression fixtures reproduce both old failures
  and pass with the fixes. All 1,763 translated BOOT references and 1,500
  English names read back correctly. All 32 ISO file checks pass; only
  BOOT.BIN and EBOOT.BIN change from 0.4.9.
- Local testing ISO: `work/output/SRWMX_EN_0.4.10.iso`. SHA-256:
  `c4a7eca06a4606426c0f9109c4288ca2db474cb2ac507c7ecb908a0566026444`.
  No GitHub release has been created.
- Fresh-boot PPSSPP testing completes the unskipped opening and reaches
  Hugo's first prologue dialogue. Native Level Up array relocation passes;
  a full Judau Level Up battle playthrough remains unverified.

## PS2 0.1.17 — 2026-10-06 (local CT/AT badge fixes)

- Centered CT and AT inside their actual 24×24 visible badge area.
- Restored the lower/right gold frame and transparent texture padding.
  Letter proportions, palettes and draw positions are preserved.
- Only two native WND image payloads change; the executable, MAP and
  all other resources retain 0.1.16 content. Asset checks pass; in-game
  visual confirmation remains pending. Local build only.
- All 37 disc-file checks pass. The full shared graphics renderer matches
  the incremental WND patch exactly. ISO SHA-256:
  `5e181905226266c4ea51f769acf219e24c62ee18e2edf851011a1924cbb3739f`.

## PS2 0.1.16 — 2026-10-06 (local weapon and battle UI fixes)

- Translated Weapons and the solid/physical weapon flag (S). Assist uses
  A to fit the native one-character attribute buffer.
- Fixed its missing terminator, preventing stale weapon names from
  spilling into attribute columns. Long weapon names fit their column
  with proportional scaling and a shared baseline.
- Abbreviated Giganos Soldier to Giganos Sldr. only in battle forecasts.
- Translated the shared Critical image and added exact whole-label English
  fallbacks for cached Will, Critical and Weapons strings.
- Native execution and preservation checks pass. Battle-animation visual
  confirmation of Will/Critical remains pending. Local build only.
- All 37 disc-file checks pass. Fresh 4x PCSX2 boot confirms all
  177 hook/reference checks and the native segment, with no opcode/TLB
  warnings. ISO SHA-256:
  `d5d904e771e2f72410b757f250d2eca89568cefa547628b5bc0eb75419b4d066`.

## PS2 0.1.15 — 2026-10-06 (local map support captions)

- Translated the native map overlays to Support Atk (red), Assist Atk
  (yellow) and Support Def (blue), following the PSP UI terminology.
- Decoded and re-encoded the native PSMT4 image upload layout. Fitted the
  English captions with a shared baseline and natural font proportions.
- Preserved the palettes, image bounds, numeric counters, executable and
  all non-caption content. Local build only; no release or push.
- Pixel round trips and all 4,096 GS address positions pass. Decoded
  assets are visually verified; actual in-game confirmation remains pending.
- Native campaign/font/difficulty checks and all 37 disc readbacks pass.
  Final ISO SHA-256:
  `ecdaa12f194f5db0a9a6b0abefde5bcec4240047311254332e9f22e1db452360`.

## Save converter handoff 0.1.0 — 2026-10-06 (documentation and references)

- Created the Retro Trans Tools handoff for PS2 ↔ PSP MX save conversion,
  including destination campaign profiles, user-selected PS2 balance and
  the existing in-game New Game difficulty selection.
- Documented observed containers, checksums, the MXBD difficulty marker,
  PSP crypto requirements, added-stage constraints and unmapped fields.
- Packaged numeric balance evidence, extraction-only card reader, pure
  checksum/marker reference functions, tests and a SHA-256 file manifest.
  Synthetic corruption/unknown-marker tests and read-only private fixture
  checks pass. No cross-platform conversion or emulator acceptance claimed.
- Local handoff only; game build remains PS2 0.1.14. No release or push.

## PS2 0.1.14 — 2026-10-06 (local save/setup/series UI fixes)

- Translated memory-card checking, system-data overwrite and saving dialogs,
  covering the alternate checking paths. Retained the native progress bar.
- Aligned Yes and No to the same left edge in the confirmation menu.
- Translated Protagonist Setup and removed the Japanese age suffix. Moved
  the Name/Nick/Age value column 32 pixels right to clear the labels.
- Replaced the partial Garmraid and Cerberus descriptions with complete
  English lines fitted to the existing portrait area. Translated Change
  Settings and Finish Setup on the final new-game confirmation screen.
- Centered series selector titles using native VWF measurements, with
  uniform scaling for long names inside the title box. Font proportions,
  baseline and the original font context are preserved.
- Native validation covers nine save-dialog branches, both protagonists,
  both six-row unit descriptions, the actual Yes/No initializer and 40
  series-title cases, including Japanese fallback and an extra-long title.
- PSP opening, both extra stages, balance and all campaign/database files
  retained. Previous builds preserved. No GitHub release requested.
- All 37 disc resource checks and fresh PCSX2 loaded-byte checks pass.
  Protagonist Setup is visually confirmed; remaining reported panels
  have native validation, with visual confirmation pending.

## PS2 0.1.13 — 2026-10-06 (local roster/System UI fixes)

- Shortened the native roster's scrolling headings to Wpn, Cost, Und, Rng,
  P.Rng and Atk. Translated the two direct roster Repair draw paths to Cost.
- Translated the actual Objectives header, including the second literal's
  pointer formed in the header call's delay slot.
- Translated all eight System rows and their choices. Used Std for the
  standard unit display choice to keep the original option spacing clear.
- Native checks execute all 18 setting selections and their 26 text draws,
  14 roster descriptors, both direct Cost paths, Objectives and fallback.
  Label/choice widths and original option values pass validation.
- Prior font, description, footer and header fixes retained. PSP opening,
  both extra scenarios, balance, campaign/database resources and prior
  local ISO builds preserved. No GitHub release requested.

## PS2 0.1.12 — 2026-10-06 (local detail/search/roster UI fixes)

- Translated Skill Search, Ability Search and Allied Units headers, including
  their Enemy/Neutral/Unit Info variants. Translated roster Status/Edit/Info,
  Will and the remaining GP-relative Move labels.
- Translated weapon Attr. and cached None/Yes/Pierce/Spread/Null/Weaken flags.
  Right-aligned values now use real VWF measurements. Used Asst in the native
  four-character attribute buffer to prevent the clipped Assist label.
- Kept compact Will/Critical/Skill labels on original storage paths as well
  as translated pointers, and moved Ammo values right to clear their label.
- Reflowed 102 skill/ability descriptions using PS2 glyph advances, at most
  512 pixels and three lines. Condensed two long ability descriptions while
  retaining their conditions, effects and exceptions.
- Native checks cover six header branches, five GP-relative draw paths,
  27 flag/width cases and 179 description-line reads. Original sentence IDs
  and all numeric database records are retained. Campaign/font/balance and
  Prologue checks pass. Visual checks are recorded separately in the reports.
- PSP opening, both extra scenarios and prior builds retained. Local only.

## PS2 0.1.11 — 2026-10-06 (local font and battle UI fixes)

- Corrected Latin dialogue proportions: native 20-by-30 dialogue cells now
  draw Latin letters at 20-by-20, with matching width measurements. The 4x
  glyph atlas and shared baseline are retained; Japanese cells are unchanged.
- Preserved full-height numbers in native half-width numeric fields, and
  shortened the terrain movement heading to Mv to leave room for the grades.
- Translated the remaining Move/Status commands, repair/personality labels,
  combat stats, Spirit Commands heading, terrain markers and weapon accuracy
  and support labels. Compact terrain labels are A/L/Sp/W/U.
- Shortened weapon headings to Power/Range/Hit and footer labels to Will,
  Critical and Skill so they leave room for their values.
- Moved Pilot Stats SP costs to the right. Longer Spirit names scale uniformly
  inside their own field and keep the baseline aligned with neighboring rows.
- Preserved the PSP opening, both extra scenarios, all existing translated
  scripts and portraits, and selectable balance. Local build only; no release.
- Native font geometry, UI name-fit/cost layout and campaign regression checks
  pass. All disc resources pass validation. PCSX2 screenshots confirm the PSP
  opening, corrected researcher dialogue and English command menu. Final
  Unit Stats, Pilot Stats and Weapon Data visual checks remain pending.

## PS2 0.1.10 — 2026-10-05 (local Prologue corrections)

- Restored the PSP's empty pre-battle events on both routes. The first spoken
  line is Hugo's Wolf 1 radio call; removed the substituted PS2 lab opening.
- Fixed Game Over falling into an unusable Intermission during the Prologue.
  Its native first-battle retry now includes the added Prologue battle slot.
- Ported the correct researcher bust-up and its dialogue expression into the
  native PS2 portrait archive. Original portrait assets and all other 201
  script blocks remain unchanged; no emulator texture replacement is used.
- Passed 98 native defeat dispatch/retry cases, native researcher portrait
  archive reads and the font/translation/balance/campaign regressions.
  Fresh PCSX2 new game confirms Hugo's PSP opening and the correct researcher
  portrait. All 37 disc resources pass validation; prior builds are preserved.
  Full in-game defeat/clear and memory-card save/load validation remains pending.
- Local build only; no GitHub publication.

## PS2 0.1.9 — 2026-10-05 (local second PSP extra scenario)

- Added PSP scenario 30, Zeorymer Sorties at Dawn, and its reworked scenario
  29, What Gnaws at the "Heart", with all six reviewed English scenes.
- Added the seventh native chapter location, deployments, native PS2 asset
  references for the additional Dragoon/Aqua rows and an English title card.
  Preserved original PS2 terrain heights, graphics and selectable balance.
- Adapted nine PSP portrait-cache commands to the native PS2 no-op, keeping
  event operands and jump indexes. Fixed objective-title group/index mapping,
  including the Prologue footer; retained the 0.1.8 chapter-number repair.
- Native loaders, progression/history, branch masks, save-field serialization,
  card reads and font/translation/difficulty/Prologue regressions pass.
  Full stage 29/30 battle clear and in-game save/load remain pending.
- Packaged from the original disc with current English resources to fit a
  single-layer DVD. New games only; no existing-save migration or GitHub release.
- Fresh PCSX2 boot and read-only loaded-byte checks pass for all hooks and
  tables, with no CPU-opcode/TLB warnings. The opening FMV was observed.

## PS2 0.1.8 — 2026-10-05 (local chapter-number fix)

- Fixed the first story title card displaying Chapter 2 after the added
  Prologue. Both native card-animation paths now display Chapter 1 there;
  subsequent story numbers also exclude the training Prologue.
- Corrected both objective-window number paths to use the same convention.
  Changed four display instructions only; native battle-clear counts, save
  fields, campaign progression, font and translated resources are retained.
- Passed 64 native card-animation cases and 24 objective-number cases across
  both robot routes, including reproduction of the old off-by-one behavior.
  Entry, scene/deployment, font/translation and difficulty checks also pass;
  retained disc resources were rehashed and both filesystems read the new ELF.
- The 0.1.8 card has not yet been visually checked in PCSX2. Objective-footer
  title lookup is a separate pending issue; battle clear/save-load and stage
  30 remain pending. No GitHub push or release.

## PS2 0.1.7 — 2026-10-05 (local Prologue entry fix)

- Fixed New Game skipping the added Prologue. Its native completion event
  hard-coded deployment group zero for both robot routes, bypassing the
  extended campaign list. Both starts now use Prologue group four; campaign
  state agrees while retaining the original initial history slot zero.
- Added execution checks for the actual New Game completion event. They
  reproduce the old skip and verify both robot routes in both balance modes,
  with unchanged stack, difficulty and initial campaign history.
- Both Prologue mission screens were reached in isolated PCSX2: Garmraid
  with PS2 balance and Cerberus with PSP balance. These UI tests resumed an
  owned New Game setup checkpoint with the entry fix migrated; fresh disc
  boot was verified separately. The objectives footer still shows the
  original stage-1 title, recorded for follow-up.
- Retained the 0.1.6 resources and added scenes. Stage 30 and full battle-clear /
  memory-card acceptance remain pending. No GitHub push or release.

## PS2 0.1.6 — 2026-10-05 (local playable Prologue candidate)

- Added the PSP Prologue battles for both robot routes, with eight English
  scene blocks, two native deployments and campaign links into stage 1.
  Reused the exact existing PS2 battlefield and matching selection image.
- Added the faceless Researcher record in unused pilot slot 433. Preserved
  all existing gameplay records, translations, native 4x VWF and balance mode.
- Fixed chapter-name writes overwriting progression counts/first locations.
  Restored the fourteen chapter records and corrected the clean builder's
  field boundary from 64 to 56 bytes.
- Native scene/deployment loads, route selectors, database checks and six
  campaign save-field round trips pass. In-game battle clear/save-load checks
  remain pending. This candidate is for new games with a separate test card;
  existing-save location migration is not implemented. Stage 30 is not yet
  ported. No GitHub push or release.
- Packaged disc boots in isolated PCSX2: added code/hooks/tables match live
  memory; opening FMV and English title-demo dialogue observed; no opcode/TLB
  warnings. Isolated controller toggle macros work around missed short taps;
  New Game setup opens. The user subsequently confirmed it skips the Prologue
  and starts the original stage 1; corrected in 0.1.7. Prologue battle
  completion and memory-card acceptance are still pending.

## PS2 0.1.5 — 2026-10-05 (local difficulty selection fix)

- Fixed the missing PS2 / PSP choices below the New Game balance message.
  The opening animation passed its fifth argument in the wrong register, so
  it never advanced. Corrected the PS2 calling convention and copied the
  complete confirmation-window vtable, including its cursor geometry methods.
- Added checks that execute five opening frames and the native render
  dispatcher, verify both labels/positions, and navigate up/down through both
  choices. Deliberately reintroducing either bug now fails the checks.
- Retained all English resources byte-for-byte, checked every preserved disc
  file hash, and verified the corrected executable through ISO9660 and UDF.
  Font/translation, 3,072 balance cases and save-marker tests continue to pass.
- Isolated PCSX2 boot passes: full native segment/hooks match RAM, opening FMV
  observed, zero opcode/TLB warnings. Visual acceptance and real save/reload
  remain pending because Windows activation returned Access is denied twice.
  No GitHub push or release.

## PS2 0.1.4 — 2026-10-05 (local optional PSP balance prototype)

- Added a native New Game dialogue with **PS2 - Original** and **PSP - Harder**
  choices. PS2 is selected initially; Cancel retains the existing mode and
  returns through the original title-menu path. Restored normal Yes/No labels
  afterward because another title-screen prompt reuses the same window.
- Harder mode uses the original PSP database's exact 139 shared enemy HP values
  (+50%) and 294 nonzero shared unit funds rewards (-20%). Excluded the PSP-only
  Dragoon occupying an empty PS2 slot. Allied HP and all other numeric fields
  retain PS2 values; the live database is never multiplied or rewritten.
- Stored a versioned difficulty marker in unused settings-tail padding for
  scenario and system/battle saves, covered by both native save checksums.
  Kept payload lengths unchanged. Old/invalid markers select PS2 balance;
  scenario mode restores before unit deserialization. No save conversion.
- Retained all English campaign/database/battle/title-card translations and
  the native 4x VWF. The PS2 campaign and one favorite-series selection remain;
  this first implementation does not bring in PSP-exclusive scenarios or all
  possible PSP event changes. No GitHub push or release.
- Passed 3,072 native record cases, fallback, original controller-handler
  notifications, confirmation/cancellation, shared-box cleanup, save-marker
  round trips and native checksum checks using both extracted save formats.
  Complete campaign-disc readback passed; final menu cleanup changed only the
  appended ELF, independently checked through ISO9660 and UDF. All other
  verified resource extents and bytes remain. Translation/font checks pass.
- Isolated PCSX2 2.8.2 boots to the opening FMV. Full native segment, all hooks
  and script tables match RAM; no unknown CPU opcodes or TLB misses. Windows
  activation still returns `GetCursorPos failed: Access is denied (0x80070005)`.
  Visual menu checks, starting/playing both modes, real save/reload and physical
  PS2 acceptance remain pending; this is a local test build.

## PS2 0.1.3 — 2026-10-05 (local campaign port)

- Ported all 49,659 readable story string slots across 186 PS2 scenes from
  the reviewed PSP campaign. Reviewed PS2 wording differences separately;
  preserved every original command array across all 192 archive blocks.
- Ported all 51,434 battle-caption entries across 370 pilot blocks. Added
  native overflow handling while retaining the original 0x4800-byte read.
- Ported 1,499 database names and all non-dummy library/help/ability/skill/
  part descriptions. Numeric gameplay records retain their original bytes.
- Ported 14 chapter names, 66 scenario records/summaries, all 198 title-card
  atlases and 404 nonempty names among 630 terrain records. Kept the PS2-only
  title "Hades Sorties at Dawn" and its source-specific summary.
- Ported opening/ending narration with original timing/end markers, 776 menu
  string locations, 32 spirit names, 23 window icons and the intermission header.
- Retained the corrected native 4x Genei LateGo VWF. No emulator texture
  replacement, gameplay rebalance, save conversion or GitHub release.
- Fixed a startup resource-heap overflow found during testing: released
  unreferenced source sentence storage and moved 2,054 long translated rows
  (320,050 bytes) to the executable pool. FIX00 is now 516,744 bytes, slightly
  smaller than the original. Sentence IDs and referenced dummy rows remain valid.
- Disc readback passes for all 37 files through ISO9660 and all eight replaced
  files through UDF. The 29 unrelated files retain their bytes and disc locations.
  All script blocks, native font checks, 45 caption/spirit cases and 4,332
  description-row reads pass. Isolated PCSX2 boot/RAM checks pass, including
  the complete English database, appended font/text segment and native hooks.
- Remaining: shared battle/status atlas artwork, other PS2 menu/layout differences,
  in-game visual/full-campaign checks and physical PS2 testing. Automated desktop
  activation returned Access is denied; screenshots did not provide usable visual QA.

## PS2 0.1.2 — 2026-10-05 (local font baseline correction)

- Corrected uneven letter alignment reported in the user's opening and stage-1
  dialogue screenshots. The old atlas resized each 80px glyph vertically to
  its independently hinted 20px bounds, producing a full original-pixel
  difference between letter bottoms.
- Retained the font's common high-resolution baseline and natural vertical
  outlines. Deep descenders have two guard rows; ordinary letter bottoms now
  vary by at most one high-resolution pixel (one quarter of an original pixel).
- Kept every glyph advance, all renderer hooks and the complete dialogue MAP
  archive byte-identical to 0.1.1. Only Latin atlas pixels change. Coverage is
  still the opening and both stage-1 routes; native 4x VWF remains in use.
- Added 85 baseline/vertical-bound checks alongside existing font execution
  and atlas tests. Stored the four user captures and a labeled atlas comparison
  in work/ui/ps2. The comparison is a specimen, not an in-game screenshot.
- Finished-disc readback passed for all 37 files and 192 scripts. Boot/RAM
  verification passes in an isolated PCSX2 profile, including the corrected
  atlas, all font/heap patches and both script/MAP tables; no unknown CPU
  opcodes. The user's running 0.1.1 session was not interrupted.
- No GitHub push/release. Corrected dialogue appearance requires a new
  in-game check; the original 0.1.1 test disc is preserved.

## PS2 0.1.1 — 2026-10-05 (local opening/stage-1 dialogue build)

- Ported the opening and both stage-1 routes from reviewed PSP English:
  1,321 translated string-table entries across five PS2 scenes. Four technical
  scene labels are retained. Later scenes and other translation areas remain pending.
- Reviewed seven PS2 variants covering 11 slots, including source differences
  involving Medius/AI1, Aqua's role, Hugo's thought and an enemy taunt. Stored
  English-only overrides with source hashes and reasons.
- Added a PS2 SRWL/archive builder preserving all 192 original command arrays
  and every untranslated string. Adjusted script-sector and MAP section tables
  for the enlarged text, retained the native 4x VWF and appended the rebuilt
  MAP/ELF while keeping all unrelated disc sectors unchanged.
- Added ISO9660/UDF readback, all-block script verification and input/source
  identity checks. The finished ISO boots in isolated PCSX2; font patches and
  updated script/MAP tables match RAM. In-game English dialogue/descender and physical PS2 checks
  remain pending. Reproduce and test instructions: docs/ps2_dialogue.md.
- User captures subsequently confirmed opening and stage-1 dialogue appears
  in English, with intact portraits/backgrounds. Uneven letter alignment was
  reported and addressed in 0.1.2; this is not a font visual acceptance pass.
- Local development build only; no GitHub push/release or save conversion.

## PS2 0.1.0 — 2026-10-05 (local font-only development build)

- Recorded the user's actual unit-stats screenshot: Latin labels and numbers,
  Japanese fallback and unit/pilot graphics show no visible clipping or overlap.
  Fresh RAM verification still passes. This is a partial visual pass; lowercase
  descenders, dialogue, other renderer contexts and physical PS2 remain pending.
- Started the separate SLPS-25345 translation port with native Genei LateGo
  Medium Latin glyphs at 96×96 (4× the original 24×24 cells), proportional
  drawing and matching width measurement. Original Japanese fallback is retained.
- Added an ELF segment for 86 glyphs and 17 hooks, moved the heap boundary,
  and kept the original BSS clear and STATIC/font region. Emulator texture
  replacement is disabled; this font is stored inside the game executable.
- Added repeatable font/disc builders, MIPS execution verification and a
  read-only PINE debugging client. Corrected EE register aliases and R5900
  floating comparison encoding during validation.
- Appended the enlarged ELF while preserving all original asset LBAs; updated
  both ISO9660 and UDF metadata, including full-sector UDF descriptor CRCs.
- Packed Latin ink into the quad's actual UV interval to avoid clipping narrow
  glyphs. Added bounds checks for all 86 atlas cells, including descenders.
- Passed 1,368 width, 20 Japanese fallback, 344 renderer and 86 glyph/upload
  execution cases. Runtime and disc verification are recorded under work/output.
  Remaining in-game visual checks and physical PS2 testing remain pending.
- No PS2 story/UI translation insertion, save conversion, GitHub push or release.
  Technical details and continuation steps: docs/ps2_vwf.md.

## Documentation — 2026-10-05

- Compared the new PS2 MX scenario/system saves with integrity-checked, offline
  decoded PSP samples. Confirmed identical payload sizes and verified both PS2
  checksum pairs; documented conversion limits in `docs/save_conversion_assessment.md`.
- Added a read-only PS2 memory-card extractor and recorded save comparison
  hashes under `work/output/`. Original saves remain unchanged; no converted
  save, game build or release was created.
- Inspected the original PS2 SLPS-25345 ISO without modifying it and documented
  measured reuse with the PSP translation in `docs/ps2_reuse_assessment.md`.
- Verified the PS2 script scene/sector tables, tagged database, battle caption
  block format and scenario title records. Recorded inventory and comparison
  counts under `work/output/`; extracted source text stays ignored.
- Recommended shared translation sources with separate PS2/PSP build tools,
  verification and Retro Trans release identities. No PS2 build or release.
- Follow-up difficulty assessment confirmed 139 matching units with exactly
  50% higher base HP on PSP. Verified that English PSP 0.4.9 preserves all 512
  original PSP HP and reward fields; recorded the comparison in `work/output/`.

## 0.4.9 release update — 2026-10-04

- Added `SRWMX-English-v0.4.1-to-v0.4.9.xdelta` at the project lead's request.
  It accepts the exact published v0.4.1 image, SHA-256
  `cf4af0243dadd37718866d7ee1a6f1f8d8974d5f55dd827644227f4e58d1c7d5`.
  Reconstructed that source from the published full patch and checked its hash.
- Both full and upgrade patches passed complete Retro Trans round trips to the
  unchanged v0.4.9 image. The full patch is byte-identical to its original release;
  the upgrade is 853,344 bytes, SHA-256
  `d5d8d5bc6f0a9cbc34a739df55631452f7f37a9fc81be896d283cabb6171b2da`.
- Extended the manifest, validation and checksum files for both paths. Updated
  the README and release instructions with source selection and upgrade commands.
  Release tag, game-source commit and all existing binary identities are preserved.
- `tools/build_release.py` now supports repeatable `--upgrade-source VERSION ISO`
  arguments and an explicit `--source-commit` for an existing target release.
- Downloaded and verified all nine updated release assets. Scoped catalog run
  37215386850 passed; the live catalog preserves all prior identities and offers
  the direct 0.4.1 → 0.4.9 Automatic route.

## Documentation — 2026-10-04

- Removed the README's Native font and artwork section and its screenshot at
  the project lead's request.
- Adapted the repository README and published v0.4.9 release page to SRW-Z's
  structure: installation and source/patch table, changes since the previous
  public release, testing status, translation method, credits and contribution
  links. Kept MX Portable's own supported source, coverage and verification facts.
- Documentation update only. Published patch, manifest, validation report,
  checksums, release tag and downloadable documentation snapshots are unchanged.

## 0.4.9 — 2026-10-04 (complete-campaign release)

- Full patch from the original Japanese ULJS-00041 ISO, prepared at the project
  lead's explicit release request. Includes all stages and route branches,
  ending, hidden/unused scenes and closing messages, all 67 chapter titles,
  and every cumulative fix through 0.4.8.
- Published as GitHub v0.4.9 from source commit `ce426bd4676df5c7ad24ea8d93605368dfed48af`.
  The 2,391,967-byte patch passed the complete Retro Trans round trip; all eight
  uploaded assets were downloaded and verified before publication. Scoped catalog
  refresh passed and the live catalog contains the exact released manifest.
- Final release readback verifies 51,366 original readable script uses,
  98,686 unchanged commands, 205 chapter-card atlases and the native 4x font.
  Battle captions: 51,892 entries, no mismatches; BOOT references: 1,761
  correct, none wrong; STATIC2 names: 1,500/1,500. Full playtesting remains pending.

- Translated the intermission screen's bitmap header to **INTERMISSION**.
  WND.BIN texture #0 now uses bold italic English inside the original text area;
  its palette, navy bar, diagonal edge and decorative lines are preserved.
  The normal full-build tool also applies this header translation.
- Based on local 0.4.8. All 31 other ISO files are byte-identical, preserving
  its story translation and intervening UI fixes. No texture replacement.
- Verified ISO readback and the intermission screen in isolated PPSSPP using
  a copied save. The live native header pixels exactly match the patched ISO.
  Capture: `work/ui/intermission_header_0.4.9_ingame.png`; verification:
  `work/output/wnd_headers_0.4.9_verification.json`.
- ISO: `work/output/SRWMX_EN_0.4.9.iso`; SHA-256:
  `3ddfe20a125fde4932d977c6a2c23a87c6e31e4bf3c021fe99f58180a4e9d2d5`.
  Release scope and application instructions: `docs/releases/v0.4.9.md`.

## 0.4.8 — 2026-10-04 (local test build, `work/output/SRWMX_EN_0.4.8.iso`, no GitHub release)

- **Active-spirit row** (unit panels):
  - label 精 is "Spr" instead of "S";
  - the codes of the active spirit commands (Fl, Fc, Ac ...) are drawn 24 px apart instead of 16
    (`insert_text.CODE_PATCHES`, 0x1D5304); 16 px fitted one kanji each, and the English codes ran
    together ("FlFc").
- Otherwise the same as 0.4.7. All checks pass; battle quotes 51,892 / 0 mismatches. Not checked in
  game.

## 0.4.7 — 2026-10-04 (local test build, `work/output/SRWMX_EN_0.4.7.iso`, no GitHub release)

- **Option screen:** "Custom" -> "Cust." for BGM Mode and Power Save. It ran into the column
  divider and past the box edge. The battle-setup "Custom ON / OFF" values have room and are
  unchanged.
- Otherwise the same as 0.4.6. All checks pass; battle quotes 51,892 / 0 mismatches. Not checked in
  game.

## 0.4.6 — 2026-10-04 (local test build, `work/output/SRWMX_EN_0.4.6.iso`, no GitHub release)

- **Menu alignment.** Per-item x offsets that centred the short Japanese words are now equal
  (`insert_text.CODE_PATCHES`): Yes / No box, Search (Spirit), Transfer (Sub), Upgrade (Weapons,
  Shield), Pilot Training (Raise Stats), battle setup (Battle Anim.).
- **Spirit / skill search grids** centred names with their own estimate (20 px a kanji, 14 px other
  characters). The estimator now returns the real width (`CODE_BLOCKS`, jump to W1 in the grid's text
  context), so "Sure Hit" lines up with its column.
- **Option screen:** 標準 "Standard" -> "Std." (it ran into Side / Wide); the two help lines explain
  it as standard 4:3.
- **Library submenu:** "Characters" / "Robots"; the box is sized for the Japanese.
- **Map terrain names translated** (暗礁空域 -> Debris Field ...): 104 names, 404 records in MAP_ADD
  MPTI (`tools/insert_tiles.py`, `work/translation/en/ui/map_tiles.json`). Earlier skipped as
  internal, but the map info box shows them. Names are at most 15 letters; 98 developer notes after
  '@' were dropped to fit.
- **Opening / ending narration timing:** the end record is back at its original position, and the
  last English line lands on the record of the last Japanese line; blank lines are spread between
  paragraphs. In 0.4.2-0.4.5 the end came about 20 lines early, and the last line repeated.
- Same story inputs as 0.4.3-0.4.5. All checks pass; battle quotes 51,892 / 0 mismatches. Patches
  read back from the built BOOT. Not checked in game.

## 0.4.5 — 2026-10-04 (local test build, `work/output/SRWMX_EN_0.4.5.iso`, no GitHub release)

- **Weapon names:** 30 names too long for the weapon list (about 150 px before Attack) get short
  display forms (`WEAPON_SHORT` in `tools/build_static2_names.py`; the glossary keeps the full
  names). Examples:
  - "D. Tomahawk Boomerang";
  - Tenku Shin Ken / Chushin Ken moves as "Shinken: ..." / "Chushin: ...";
  - "Twin 25mm Autocannon".
- **Level Up screen:** header "Spirit Commands" -> "Spirits". It ran into "Skills".
- **Battle setup:** Support values Support Atk / Assist Atk / Support Def. "Support Attack" ran past
  the box.
- **Pilot status:** personality 超強気 "Super Strong" -> "Strong+". It ran into the Will label; both
  copies changed.
- **Koji, stage 2:** "It's a TFO, not a UFO. I built it back when I was at the Watson Institute in
  America." It answers Beecha calling it a UFO.
- Same inputs as 0.4.3 / 0.4.4 otherwise. Checks pass; battle quotes 51,892 / 0 mismatches. Not
  checked in game.

## 0.4.4 — 2026-10-04 (local test build, `work/output/SRWMX_EN_0.4.4.iso`, no GitHub release)

- Same inputs as local 0.4.3 (all 59 story files, chapter cards, battle quotes, UI), plus three
  dialogue fixes reported in game:
  - Aqua, stage 2: "Besides, if anything, I like them older, not younger."
  - Blacky, stage 3: "...what of the Earthling forces on the near side of the Moon, the ones called
    Giganos?" (勢力 = forces, not "group").
  - Elvy, stage 3: "Captain Shitow, I know you're with Intelligence, and I'm asking anyway. Just
    answer yes or no." ("in intelligence" read as "smart").
  - The archived first drafts keep their original text.
- **Battle-quote overflow choice is now deterministic.** Lines of equal length were picked in
  Python's per-run set order, so two builds could differ in one block. Both were valid.
- **Checks:**
  - every ISO file other than MAP_ADD.BIN and BATTLE2.BIN is byte-identical to 0.4.3;
  - battle quotes: 51,892 entries, 0 mismatches;
  - the three new lines are present and the old ones are gone.
- Not checked in game.

## 0.4.3 — 2026-10-04 (local test build, no GitHub release)

- Inserted the prologue and every translated stage/group through the ending,
  hidden stage, unused scenes and closing/save messages: all 51,366 original
  readable script uses across 203 blocks. Preserved all 98,686 script commands
  and all source-required blank segments.
- Rebuilt from the original Japanese ISO with the native Genei LateGo 4x font,
  all 67 chapter titles, battle quotes, UI translations and the narration,
  banners, series-name and dialogue fixes described below.
- Verified the finished ISO against every translation input, original script
  command, chapter atlas, native font payload and unrelated ISO file. Battle
  quote readback checked 51,892 entries with no mismatches.
- Booted in an isolated PPSSPP instance and loaded a copied test save with
  texture replacement disabled. Verified the live native font payload and all
  18 hooks. Located the actual 262,144-byte map-script heap; the previously noted
  1,200,704-byte pool holds other resources. All five enlarged map scripts passed
  native replacement allocation and complete ISO-read comparison with the test
  scene's non-script allocations retained. The original map script and allocator were restored.
- Native loading also passed for the ending and closing-message blocks. Exact
  ending text displayed in a temporary dialogue renderer probe, with source bytes
  restored afterward. This verifies rendering, not playing the ending scene.
  A complete playthrough and physical PSP testing remain pending.
- Restored all 59 canonical story inputs from public English files and the
  original ISO; all review fingerprints, source-use coverage and font checks
  reproduced without private coordinator journals. Public annotation cleanup
  preserves the English text apart from the three separately reviewed seed fixes.
- Local ISO: `work/output/SRWMX_EN_0.4.3.iso`; SHA-256:
  `e3d88c4a93c355e2e79ca5a99b45ddabe9957cb3d08397e519b43b4f47c4b352`.
  No GitHub release is authorized or created.

## UI and narration work — 2026-10-04 (included in local 0.4.3)

- **Opening / ending narration.**
  - **Gap fixed:** the narration is a script of (delay, 7, line) records with blank-line records at
    the Japanese paragraph positions. The English paragraphs break elsewhere, which left gaps
    mid-paragraph.
  - **Stall fixed:** unused line slots were empty strings, which the script treats as its end
    marker, so the narration stopped and waited for START.
  - **Change:** both scripts are rewritten (`insert_text.patch_narration_script`): the English
    lines, one blank line between paragraphs, the original trailing blanks, then the end.
- **Battle / status-effect banners redrawn in English** (援護攻撃 → Support Attack, パイロット気力減少 →
  Pilot Will Down, barriers, and so on). 58 images, in both copies (STATIC2_ADD and MAP_ADD).
  `tools/redraw_banners.py` uses each banner's own colour ramp, Bahnschrift Bold Condensed and a
  dark outline. The pointer arrows under Gravity Wave Beam / Entrance / EWAC are kept.
- **Series names:** Zeta Gundam and Gundam ZZ on the series pick screen were Japanese. That copy
  spells them with the Greek letter Ζ, which the string scanner skipped. `text_inventory.jp_text` now
  accepts Greek / Cyrillic, which found only these two strings.
- **Support / assist command menus:** items left-aligned. "Status" and "Done" had per-item offsets
  that centred the short Japanese words (data table at 0x28BD68 / 0x28BDF8).
- **Dialogue fixes:**
  - prologue ??? line: "...the closer of the two first" (was "the nearest" with no object);
  - Beecha (prologue and stage 1): "If it's a bad time for us, it's a bad time for the enemy too...".
- **Script blocks:** s0950 (0x2F000) is now also above the old maximum block size, like s0210.
- Not checked in game; the narration plays over a movie that the test capture cannot see.

## Translation work — 2026-10-04 (inserted into local 0.4.3)

- Completed coordinator review of all remaining dialogue: 16,661 fresh rows,
  21,257 full rows and 235 packets. All final lines fit the native font.
- Unused scenes: 876 fresh rows and all 921 original uses checked. Removed
  seven unsupported ejection-method inferences and retained source cutoffs.
- Closing/save messages: 91 fresh rows and all 95 uses checked within their
  14 separate sketches, preserving jokes, poems and interrupted quotes.
  Inserted into local 0.4.3; broader game testing remains pending. No release created.
- Masked short source excerpts in public review notes and omitted source-text
  expectations; retained English explanations, names, placeholders and links.
- Completed hidden-stage review: 687 fresh rows, 877 full rows and all 1,010
  original uses checked; preserved both pilot-assignment options and all routes.
  Two measured draft overflows shortened. Corrected a neutral acknowledgment
  and one reused decision response, keeping initial drafts and earlier owners.
- Prepared all remaining routes, final/ending, hidden stage, unused scenes and
  save messages: 16,661 fresh rows across 235 packets using Sol 6.1 Medium.
- Completed and reviewed stages/groups 31–58: 16,661 fresh rows and 21,257 full rows.
  All final lines fit; measured overflows in stages 33, 34, 36, 38, 39 and 40 required shortening.
  Full initial drafts, decisions and measured widths remain.
- Corrected one demonstrated stage 33 source address typo in English only;
  retained uncertain wordplay, cultural references and incomplete source clauses.
- Extended campaign validation and context-review tools to separate manifests;
  earlier stage review records retained. Unused scenes and save messages follow.
- Reconciled source-ranked Chief Zuril addresses in stages 30, 33 and 38;
  restored missing titles, preserved initial drafts and rechecked actual font fit.
- Added reusable original-command defeat-template audit; it records ordinary
  uses separately for individual review and never approves translations.
- Reviewed stage 39 countdowns, alternate outcomes and all reused scene uses;
  clarified omitted allied/enemy subjects in final while preserving the draft.
- Sourced stage 40 cultural names, geography and scientific stems; fictional
  compounds and poetic wording retain explicit licensed-provenance limits.
- Completed stage 40 with seven packets from six actual translators; reviewed
  all reused scenes and retained source omissions, time changes and reveal order.
- Completed stage 41 with six actual translators; reviewed all 56 fresh flags
  and every reused scene use. All drafts and finals fit without compression.
  Corrected three final Bright titles and preserved the Dolem destruction question;
  retained source-ranked address, technical-label and unnamed-recipient uncertainties.
- Completed stage 42 with six actual translators and six packets; reviewed all
  33 fresh flags, all reused scenes and conditional event order. Every full draft
  and final fits without compression. Preserved the unfinished fortress accusation,
  localized the clone-making pun and retained the later escort’s unknown identity.
- Completed stage 43 with seven packets from six actual translators. Reviewed
  all 67 fresh flags and every reused scene use; all drafts and finals fit without
  compression. Kept false reports, implanted memories and deliberate name confusion;
  normalized honorifics, comic suffixes and fixed names while preserving full drafts.
- Refreshed all seven Akurasu MX term tables (485 entries); exact guard-title and
  cosmological labels retain documented licensed-provenance limits.
- Completed stage 44 with six actual translators and six packets; reviewed all
  58 fresh flags and every reused scene use. One measured defeat-list overflow
  was reflowed across its original three lines with all five units and conditions
  retained; no dialogue compression. Preserved both memory-recovery branches,
  alternate-world claims and interrupted sentences. Added sourced short names
  and sword reading; descriptive fictional terms retain provenance flags.
- Completed stage 45 with eleven packets from six actual translators; reviewed
  all 834 fresh rows and every reused occurrence. Three measured overflows
  were shortened with full drafts preserved; all final rows fit. Kept the
  false death report, memorial chronology, sensory injury, indoctrination
  distinction and concert deception. Reconciled Akurasu magazine/program titles
  and explicit enemy exclusions; no build or release created.
- Completed stage 46 with nine packets from six actual translators; reviewed
  all 677 fresh rows and every reused occurrence. One initial overflow and one
  later canonical-name overflow were shortened only after measuring; all final
  rows fit. Preserved concealment, rescue logic, false accusations, broadcast
  intent and numerical thresholds. Corrected the full Giganos name to Akurasu’s
  United Lunar Empire Giganos in stages 6, 30 and 46, with renewed context and
  font checks; initial drafts unchanged. No build or release created.
- Completed stage 47 with six actual translators; reviewed all 210 fresh
  rows, 22 flags and every reused occurrence. All initial and final rows fit
  without compression. Corrected connected horse wordplay with independent
  review, preserved rescue direction and both surrender paths, and documented
  Borne attribution, footwear wordplay and Ruri’s unresolved I/we scope.
  No build or release created.
- Completed stage 48 with seven packets from six actual translators; reviewed
  all 534 fresh rows, 38 flags and every reused occurrence. One measured
  initial overflow was shortened with full draft retained; all final rows fit.
  Preserved Rubina’s reveal, family possessives, mission conditions, radioactive
  crash deadline and homecoming choices. Reconciled painted-label wordplay,
  Medifo spelling and source-short Black Great. No build or release created.
- Completed stage 49 with thirteen packets from six actual translators;
  reviewed all 992 fresh rows, 176 flags and every reused occurrence. One
  measured draft overflow was shortened; every final row fits. Preserved
  conditional events, soul references, source claims and both self-destruct
  conditions. Corrected Kaworu subject/sound wording and Rei’s reused question
  with independent context review. No build or release created.
- Completed stage 50 in six packets from six actual translators; reviewed
  all 377 fresh rows, 58 flags and every reused occurrence. Three measured
  draft overflows were shortened with full drafts preserved; every final
  row fits. Retained the truce, clone reveal, defeat order, core claims and
  fleet briefing. Corrected a missing stutter and Commander address with
  independent context review. No build or release created.
- Completed stage 51 in six packets from six actual translators; reviewed
  all 390 fresh rows, 71 flags and every reused occurrence. One measured
  defeat-condition overflow was shortened with all alternatives retained.
  Preserved family relations, medication stakes, ship escort, conditional
  events and Zero’s backup reveal. Independent review corrected an inside
  joke and documented an ambiguous warning. No build or release created.
- Completed stage 52 in six packets from six actual translators; reviewed
  all 392 fresh rows, 107 flags and every reused occurrence. Three measured
  fixed UI overflows were shortened with every condition retained; no dialogue
  compression. Corrected negation, pronouns and guardian identity; preserved
  distinct conditional handlers and unresolved legend referents. Enforced the
  existing Hyribead spelling and added persistent guards. No build or release.
- Completed stage 53, Soul's Refrain, in eleven packets from six actual
  Sol 6.1 Medium translators; reviewed all 836 fresh lines, 142 flags and all
  92 uses of 44 non-template reused lines. One measured dialogue overflow was
  shortened with all details retained; every final line fits. Preserved
  conditional scenes, repeated threats, source hypotheses and unsaid clauses.
  Enforced existing SEELE and Far East Command spellings. No build or release.
- Completed stage 54, Across Infinite Time, in twelve packets from six actual
  Sol 6.1 Medium translators; reviewed all 919 fresh lines, 329 flagged lines and all
  109 uses of 64 non-template reused lines. Three measured dialogue overflows
  required shortening and one victory condition required reflow; all final
  lines fit. Preserved conditional scenes, reveal order, wordplay, qualified
  claims and unfinished replies. Corrected one reused agreement in this stage
  without changing its earlier owner. No build or release.
- Completed the final stage and ending with six actual Sol 6.1 Medium
  workers: all 1,000 fresh rows, 396 fresh flags and 80 non-template reused
  uses reviewed against original context. All 1,210 final rows fit; two initial
  overflows required shortening. Preserved drafts and source uncertainties.
- Corrected the final-stage singular-object identification only in its current
  context; enforced Harry and source-specific naval ranks with measured fits,
  and refreshed exact earlier-stage review fingerprints after proven name-only
  deltas. Added source-bound ending terminology. No build or release.
- Enforced main Akurasu Raideen spelling in five owned lines across stages
  2, 35, 54 and 55 after a full final-corpus scan. Preserved drafts, remeasured
  fit and refreshed completed-stage review records. No build or release.
- Recorded source-backed speaker aliases and supplemental terminology. Further
  GitHub releases require the user's explicit instruction for that build.

## 0.4.2 — 2026-10-04 (unpublished local build, `work/output/SRWMX_EN_0.4.2.iso`)

- Translated every chapter-card title, covering all 67 scenarios, both starting
  routes, route branches, later stages, the hidden stage and the final stage.
- Enumerated 205 native bitmap copies: translated 160 Japanese copies and
  preserved 45 existing English copies. Two Pursuer placeholders are included.
- Genei LateGo captions fit one or two lines at 20 px, with complete descenders.
  Every palette, non-title pixel, background, chapter number and animation is
  preserved. No emulator texture replacement.
- Added guarded reproduction tool and per-copy source/palette hashes. Checked
  every changed rectangle and visually reviewed all translated title previews.
  Reopened the ISO and verified all 31 other files unchanged from 0.4.1.
- Native PPSSPP checks cover Stage 1 and a two-line renderer probe; full campaign
  and physical PSP playtesting remain pending. Story coverage remains 1–30.
- Full patch from the original Japanese ULJS-00041 ISO uses Retro Trans
  manifests, whole-image round-trip validation and release checksums.
- GitHub release returned to draft and removed from the active catalog at the
  user's request. Further releases require explicit permission.

## 0.4.1 — 2026-10-04 (`work/output/SRWMX_EN_0.4.1.iso`)

- Translated the requested Kaine save-message line in all three identical uses
  (`end_mes:21`, `:26`, `:31`). The English fits two dialogue lines.
- Translated the stage 1 Super chapter card to **Visitors from the Beyond**.
  Its lettering was located in `PACKMAPC2_ADD.BIN` at `0x14e1480` by matching
  the live GPU texture against the archive. Only the title's first 40 bitmap
  rows are edited; Chapter animation, digits, background and geometry remain.
- Native ISO asset patch with Genei LateGo Medium; no emulator texture pack.
- Incremental build from 0.4.0 preserves its stage 1–30 dialogue, battle quotes,
  UI and font fixes. The other 202 script blocks and all other MAP data are
  unchanged; the script area does not grow.
- Reopened the finished ISO and verified every patched file against the prepared
  bytes. Font copyright and SIL OFL notices accompany the build. See
  `docs/chapter_cards.md` and `work/output/screenshot_text_0.4.1_verification.json`.
- Verified the translated title card in isolated PPSSPP with texture replacement
  disabled; the live atlas matches the ISO pixel-for-pixel. Screenshot:
  `work/ui/chapter_card_0.4.1.png`. SHA-256 comparisons confirm the other 30 ISO
  files, including BOOT/EBOOT, fonts and battle data, are unchanged from 0.4.0.
- First GitHub publication packages this exact ISO as a full xdelta patch from
  the original Japanese ULJS-00041 image. README and release notes follow the
  SRW-Z project format. Retro Trans's builder verifies the complete patch round
  trip and supplies the standard manifest, validation report and checksums.
- Added source restoration from scene/string locations, release-building tools,
  translation instructions and font license notices. Only final English dialogue
  copies are committed; Japanese script and game images stay local.
- Published the 1,396,947-byte patch after full ISO round-trip verification and
  verification of downloaded GitHub assets. Registered v0.4.1 in the live
  Retro Trans catalog; the scoped refresh completed successfully.

## 0.4.0 — 2026-10-03 (test build, `work/output/SRWMX_EN_0.4.0.iso`)

- **All story dialogue, stages 1-30, is now in the build.** Earlier builds only had the prologue,
  which is why stage 2 was still Japanese. The source is the reviewed `stageNN_campaign_full_merged.json`
  files plus the prologue. 26,483 script strings were replaced and the script area grew by 649
  sectors.
  - **One scene over the old limit:** s0210 (stage 8 map) is 0x30000 bytes, larger than any original
    block (0x25000). Script blocks are malloc'ed at their exact size from a 1.2 MB heap (heap object
    at 0x2F0E70), so the build now allows up to 0x40000 and prints a NOTE for such scenes.
  - **Watch stage 8** for "Malloc Memory Over".
- **Raise Stats screen:** labels shortened to Mel / Rng / Acc / Eva / Skl / Def. They overlapped the
  values.
- Includes everything from 0.3.3 (battle quotes, font fixes, help width).
- **Checked in game** (portable PPSSPP copy, `work/build/ppsspp_portable/`):
  - hero setup labels, favorite series text;
  - stage 2's opening dialogue (Genzo Umon) is English;
  - text checks and battle-quote verify pass (51,892 entries, 0 mismatches).
- **Not found yet: the chapter title card** ("Chapter.01" over the stage title). It is an image, not
  in TX48 / GIM form in WND, STATIC2, MAP_ADD, IM_ADD, OPWND or D2MAP. IM_ADD sub-file 2 is 146
  raw 8-bit 512x272 backgrounds, and the card is not among them. Still to search: IM_ADD sub-files
  1 and 3-8 (P2IG format), FACEPACK / SFACEPAK.

## 0.3.3 — 2026-10-03 (test build, `work/output/SRWMX_EN_0.3.3.iso`)

- **Screen tabs no longer squeezed** ("Upgrade Unit", "Unit Stats", and so on, drawn 12x16). The
  narrow-font cut-off goes from 0.7 to 10/13, so 12x16 is scaled by the height. 14x18 library text
  and other near-square fonts are unchanged.
  - "Character Library" and "Sortie Preparation" (111 px) are 3 px over their 108 px tab; the
    game's own fit-to-width squeezes them about 3%.
- **Help window rows rewrapped to 416 px** (spirit, skill, ability and help descriptions, 448-464
  before). The help bar at the top of the screen holds about 420 px. The Sure Hit text ran past it
  (reported in game).
  - The Connect ability text (Xabl 34 and its help copy) was shortened to stay within 3 rows.
- Otherwise the same as 0.3.2. Not checked in game.

## 0.3.2 — 2026-10-03 (test build, `work/output/SRWMX_EN_0.3.2.iso`)

- **Battle message text no longer stretched sideways.** The battle box (and some name headers) draw
  with a font wider than it is tall, which made English look squashed vertically (reported in
  battle). Latin glyphs in any font wider than tall are now scaled by the height, like the narrow
  value fonts since 0.2.2. This only makes text narrower, so nothing new can overflow. All 8 font
  sites, `vwf_patch.size_from_height`.
- Otherwise the same as 0.3.1. Not checked in game.

## 0.3.1 — 2026-10-03 (test build, `work/output/SRWMX_EN_0.3.1.iso`)

- **New-game series pick screen:** the series name in the header is centred again. The game centred
  it by counting 16 px per character (Japanese width), so English names started off the left edge.
  The counting loop now calls the real width function, which knows the variable-width font
  (`insert_text.CODE_BLOCKS`, applied by `patch_centering`). The longest name (Machine Robo:
  Revenge of Chronos, 223 px) fits the box (about 265 px). Not checked in game.
- Otherwise the same as 0.3.0 (battle quotes included).

## 0.3.0 — 2026-10-03 (test build, `work/output/SRWMX_EN_0.3.0.iso`)

- **Battle quotes in English.** All 10,227 lines (51,587 strings) from the 27 translated batches
  are in this build, done by `build_patch.py ... --battle` (`tools/battle_quotes.py`).
  - Each pilot's block keeps its records and gets English strings.
  - The rebuilt quote sub-file (3.2 MB) is appended to BATTLE2.BIN and the header points to it.
  - The STATIC2 pilot table is updated.
  - 45 long lines that do not fit their block's fixed 0x4800 read are served from a PRX table
    through three hooked pointer sites.
  - Format and loader: `docs/battle_quotes.md`.
- Verified by reading the ISO back: every quote entry matches its translation (0 mismatches).
  **Not yet tested in game** (the user is testing). Battle box width is an estimate (2 lines x 352 px).
- Everything else as 0.2.3. Still Japanese in battle: the Will (気力) label and the SHIELD-area
  graphics on the battle HUD (images, not yet redrawn).

## 0.2.3 — 2026-10-03 (test build, `work/output/SRWMX_EN_0.2.3.iso`)

- **Battle and status icons redrawn in English** (`tools/redraw_wnd.py`, WND.BIN, 24 textures, done
  by the build with `--text`):
  - Large battle icons: ATK CTR SUP SIM SHP AST EVA DEF.
  - Small battle icons (two sets): AT CT SP SM SH AS EV DF.
  - 16 px status icons: ST WP MB AR DS MV, in the style of the game's own HP icon. Three letters do
    not fit in 14 px.
  - Each icon keeps its frame and palette; the English is drawn in the icon's own colours with a
    dark outline.
  - The two-letter forms are `en_icon` in `work/translation/en/ui/textures.json`; help entries 108
    and 120 explain them.
- Checked in game: the battle setup window (enemy attack, counter choice). Screenshot:
  `work/ui/text_0.2.3_battle_setup.png`.
- Still Japanese: the screen headers (INTERMISSION, SORTIE PREP), the battle and status-effect
  banners in STATIC2 / MAP_ADD, and the title logo.

## 0.2.2 — 2026-10-03 (test build, `work/output/SRWMX_EN_0.2.2.iso`)

- **Squeezed values fixed.** Many screens draw values with a font much narrower than it is tall:
  10x15 for status-screen numbers and rank letters, 10x16 for weapon-list numbers. The Japanese game
  uses this to make full-width digits look half-width, but it squeezed our Latin glyphs to 60-67%
  width. When width/height is under 0.7, Latin glyphs are now scaled by the font height, so they
  keep normal proportions. Squarer fonts (labels, 12x16 tabs, 14x18 library text) are unchanged, so
  text already fitted to them does not move.
  - All 8 VWF sites are covered (`vwf_patch.py`: `hctx`, PRE stubs for W1/W3, and the native 4x
    renderer stubs).
- **Digits:** tabular width 10 (was 12), with no extra stretch. 0.2.1's wider digits were treating
  the same squeeze.
- **Pilot status spirit list:**
  - The cost column moved 14 px right (`insert_text.CODE_PATCHES`).
  - Accelerate / Inspiration / Super Guts / Encourage / Disturbance use the short forms already used
    on the map spirit menu (Accel, Inspire, S. Guts, Encour., Disturb).
  - akurasu's names are kept in the glossary; the short forms are listed in
    `docs/glossary_decisions.md`.
- **Skills:** Support Attack / Support Defend -> Support Atk / Support Def (Lv and +), Enhanced Human
  Lv -> Enh. Human Lv, Clear Mind Still Water -> Clear Mind. Applied in both copies (BOOT pilot screen
  table and STATIC2 names).
- **Hero / partner setup:** labels Name / Nick / Age without colons ("Name:" ran into the name).
- Checked in game: unit status, pilot status, weapon list, hero setup, Robot Library, opening
  narration. Screenshots: `work/ui/text_0.2.2_*.png`.
- Not fixed yet: on the new-game series pick screen, long series names ("Neon Genesis Evangelion",
  "Martian Successor Nadesico: Prince of Darkness") run past the left edge of the header box. That
  box uses a 16x20 font and was already like this before this build. (Fixed in 0.3.1.)

## Unreleased (after 0.2.1)

### 2026-10-03: Battle quotes decoded and sent to translation
- `BATTLE2.BIN` sub-file 5 decoded enough to export the quotes with their speakers: each pilot's
  block is found through a pilot table in STATIC2 (0x17E1C0). Details: `docs/battle_quotes.md`.
- `tools/battle_quotes.py`: export of 10,227 unique lines (51,587 in the game) into 27 batches
  grouped by series and pilot, a 2-line fit check, and batch merge and check commands.
- Translated by 27 Opus 5.5 agents at medium effort, one per batch, following
  `work/translation/en/battle/BRIEF.md`. Output: `work/translation/en/battle/batch_NN.en.json`.
  All 10,227 lines are done and all fit in 2 lines (`battle_quotes.py check`: 0 problems). No
  Japanese sentences are in the notes. 382 translator uncertainties, including 107 about names or
  attacks missing from the glossary, are in `work/translation/en/battle/uncertain.md` for review.
- Not inserted into a build yet; the reinsertion needs the sub-file re-laid out.

## 0.2.1 — 2026-10-03 (test build, `work/output/SRWMX_EN_0.2.1.iso`)

- **Wider, fixed-width digits.** Numbers looked squeezed next to the Japanese original (reported on
  the weapon list). Every digit now has the same advance (12 of 18 px, was 6–10 by ink width), and the
  glyphs are drawn 1.2× wider and centred. Columns of numbers line up again. Changed in
  `make_latin_font.py` (DIGIT_W / DIGIT_STRETCH) and `vwf_patch.width_table`; the 4x atlas follows.
- Checked in game: weapon list and unit status screen fit with the wider digits.
  Screenshots: `work/ui/text_0.2.1_*.png` (before / after: `text_0.2.1_digits_before_after.png`).
- One UI label got wider than its Japanese original: the keyboard page tab "ABC/123" (+5 px). Not
  yet checked in game.
- Otherwise the same as 0.2.0.

## 0.2.0 — 2026-10-03 (test build, `work/output/SRWMX_EN_0.2.0.iso`)

- **All non-dialogue text inserted** (`tools/insert_text.py`, `build_patch.py --text`): BOOT.BIN UI,
  narration, locations and save messages; STATIC2 names, descriptions, help, library, stage
  chapters / locations / titles / summaries, spirit names; PARAM.SFO title. Same dialogue as 0.1.5
  (prologue), same 4x font. Graphics with Japanese text are not redrawn yet; BGM titles stay Japanese.
- BOOT.BIN: 1,076 strings moved to a block appended to the PRX; 1,243 data pointers and 525 code
  references rewritten.
- STATIC2_ADD.BIN keeps its exact size (the game reads a fixed 0x3692C0 bytes into a fixed memory
  map). 3,694 strings that do not fit (364 KB, mostly library text) live in a PRX overflow table;
  the Strg / Sent / summary / spirit-name getters are patched to follow it. Details:
  `docs/text_insertion.md`.
- Tested in an isolated PPSSPP instance: title, OPTION, both libraries, demo select, save dialog,
  hero setup and rename, objectives, map command menu, spirit list, unit status, weapon list and
  details. Fixed in game: labels that ran into fixed-position values (status screen, libraries,
  rename screen, hero setup), weapon-list headers, the hero unit description rows, stage-number
  fragments, five spirit names shortened for the spirit list. Screenshots: `work/ui/text_0.2.0_*.png`.
- Not yet tested: intermission screens, battle screens, stage title cards and summaries, opening
  narration. Not tested on real hardware.
- New tools: `insert_text.py`, `verify_text_build.py`; `textfit.wrap` gained an `indent` option.
  Font licence notice: `work/output/SRWMX_EN_0.2.0_FONT_LICENSE.txt`.

## Unreleased (after 0.1.5)

### 2026-10-03 — All remaining non-dialogue text translated
- Scope: everything in `docs/text_inventory.md` except dialogue, battle quotes, movies and BGM titles.
  Nothing is inserted into a build yet; 0.1.5 is unchanged.
- STATIC2_ADD.BIN: 676 description and help entries (`work/translation/en/static2/descriptions.json`,
  `help.json`; 117 help entries reuse the matching description), all wrapped within their boxes;
  1,500 names (`names.json`: glossary names, 99 romanized voice actors, unit height/weight);
  32 spirit names (`spirits.json`; 15 are longer than the 12-byte inline field and need it moved);
  chapter names, 41 stage locations, 68 stage titles (akurasu wording, shortened to the 27-letter
  field where needed, full title kept) and 69 stage summaries (`scenario.json`).
- BOOT.BIN: opening narration (25 lines) and ending epilogue (31 lines), 34 intermission locations
  and 27 save / Memory Stick messages (`work/translation/en/ui/boot_text.json`); strings shown by the
  PSP system (save list, system dialog) are kept as plain ASCII.
- Graphics: English for the 26 WND.BIN icons and headers, the 58 battle/status banners (both
  copies), the title logo, icons and the PARAM.SFO title (`work/translation/en/ui/textures.json`).
  Icon abbreviations (ATK CTR SUP SIM SHP AST EVA DEF, STA WPN MOB ARM DIS MOV) match the help text.
  Images are not redrawn yet.
- Glossary consistency: "Power Riser (Garudi)" written as "Power Raiser (Garudi)" (akurasu majority
  spelling, 9 of 10). "Operation Bagration" replaces akurasu's misspelling "Baglicion"; chapter 5
  is "Turbulent Continent" (the game says 大陸) instead of akurasu's "Turbulent Earth".
- New checks: `tools/check_static2_text.py`, `tools/check_scenario.py`, `tools/check_boot_text.py`,
  `tools/build_static2_names.py`, `tools/merge_help.py`. `textfit.wrap` takes an `indent` argument
  (default unchanged) so help, summaries and narration wrap without the dialogue indent.
- Kept in Japanese on purpose: debug messages, katakana sort readings, map tile names (internal:
  cut off mid-word in the original records) and possible placeholder keys (see boot_ui.json).

### 2026-10-03 — Weapon names and BOOT.BIN UI translated
- Glossary: 66 weapon names and 2 part names that had no English were added to
  `work/glossary/campaign_terms.json` (source batch: `work/glossary/unused_weapon_additions.json`),
  following existing spellings (FA, FL, IRM Pod, Hand Rail Gun, Gravity Blast). None of the 66
  weapons is used by any unit in MX Portable; 4 are flagged uncertain. Every unit, pilot, weapon,
  skill, ability and part name now has English except the placeholder 無し ("None").
- UI: English for all 1,162 BOOT.BIN UI strings in `work/translation/en/ui/boot_ui.json`
  (959 translated; symbols, digits, debug text and possible placeholder keys kept). Stat and
  system terms follow akurasu (Melee, Ranged, Accuracy, Evasion, Skill, Defense, Will, Mobility,
  Armor, Weak/Normal/Strong/Super Strong); skill, spirit and part names follow the glossary.
  Two-row skill help is written so that shared rows read correctly with every partner row.
- New `tools/check_ui.py`: coverage, format codes, drawable characters and width against the
  Japanese. 68 strings are wider than the widest Japanese entry of their list; they need checking
  in game. 7 open questions are listed in the file's `uncertain` field. Not inserted into a build.

### 2026-10-03 — Non-dialogue text inventory
- New `tools/text_inventory.py`: exports every non-dialogue Japanese string with location, size,
  owner and glossary English to `work/source/text_inventory/` (local only, contains Japanese).
  BOOT.BIN strings are found through relocation targets, so each entry is known to be movable.
- New `docs/text_inventory.md`: 24 text sources. About 32,000 Japanese characters still need
  English outside the dialogue and the (already translated) library; the glossary already covers
  most unit, pilot and weapon names. Fixed-size fields (spirit names, stage titles) are flagged.
- Graphics with Japanese reviewed on contact sheets in `work/ui/textures/`: 26 in WND.BIN, the same
  58 banners in both STATIC2_ADD.BIN and MAP_ADD.BIN, the title logo and three icons.
- Not checked: the 33 videos in MOVIE.BIN and battle animation graphics. No build change.

## 0.1.5 — 2026-10-03 (test build, `work/output/SRWMX_EN_0.1.5.iso`)

- Fixed truncated descenders in the native 4x atlas. The 60 px source glyph
  for g extends to row 75, below the old 72 px temporary canvas. Render into
  a larger temporary canvas before cropping/packing the complete glyph.
- Restored g, j, p, q, y and comma. Every other packaged glyph is byte-identical
  to 0.1.4. Glyph placement, VWF widths, renderer code, memory use, Japanese,
  translation wording and included prologue scenes are unchanged.
- Added a check against the complete FreeType glyph masks to catch source
  clipping. Packaged ISO/font/hooks/relocations and all 21,586 row fit checks
  pass. Comparison: `work/ui/font_descenders_0.1.5.png`; reports in
  `work/output/font_0.1.5_verification.json` and
  `work/output/font_0.1.5_descender_check.json`.
- Verified the updated atlas/code/hooks in an isolated PPSSPP instance, with
  texture replacement disabled. A breakpoint on g confirmed its updated
  atlas row, 72 px texture height and unchanged 8 px advance. In-game capture:
  `work/ui/font_native4x_0.1.5_dialogue.png` (software renderer, PSP resolution).

## 0.1.4 — 2026-10-03 (test build, `work/output/SRWMX_EN_0.1.4.iso`)

- Added a native 4x Latin font atlas inside BOOT/EBOOT, with no emulator
  texture replacement. Genei LateGo is rasterized from the TTF at 60 px in
  72x72 cells; the renderer samples it at the existing on-screen text size.
  VWF widths, line wrapping, translation wording and Japanese cells are unchanged.
- Patched all four renderers, four width functions, four glyph lookups and
  four texture-height instructions. Latin rows upload as 512x128 4bpp textures.
  Extended the original PRX load segment after its original memory allocation;
  zero-initialized BSS is retained. Additional game memory: 256,216 bytes.
- Verified packaged atlas/code/hooks/relocations and matching BOOT/EBOOT.
  All 21,586 checked rows fit. An isolated PPSSPP instance with texture
  replacement disabled reached the prologue and displayed translated dialogue.
  Live checks matched the relocated code and atlas, and confirmed 512x128
  uploads / 72 px texture height / unchanged 14 px W advance.
- Evidence: `work/output/font_0.1.4_verification.json` and
  `work/ui/font_native4x_0.1.4_dialogue.png`. The screenshot uses the software
  renderer at PSP display resolution; a 4x hardware-rendered screenshot and
  physical PSP testing remain unverified. The test ISO contains the prologue;
  campaign insertion remains pending. SIL OFL notices accompany the ISO.

## 0.1.3 — 2026-10-03 (test build, `work/output/SRWMX_EN_0.1.3.iso`)

- Replaced HarmonyOS Sans Condensed with Genei LateGo v2 Medium, from the
  official v2.1 separate-TTF package: https://okoneya.jp/font/genei-latin.html.
  Rendered at 15 px without Latin shadows; original Japanese cells retained.
- Regenerated the atlas and matching VWF table/hooks. Latin advances vary:
  i = 3 px, M = 12 px, W = 14 px at the dialogue font size. Font glyphs do not
  clip their 18x18 atlas cells. The font uses SIL OFL 1.1; source copyrights and
  licence are in `work/output/SRWMX_EN_0.1.3_FONT_LICENSE.txt`.
- Verified the packaged ISO atlas, BOOT/EBOOT equality, VWF table and all eight
  hooks. All 21,586 checked rows (562 prologue plus 21,024 campaign rows) fit.
  Translation wording is unchanged. Test ISO includes the prologue, as in 0.1.2;
  campaign insertion and emulator validation remain pending.
- Added reusable font preview/verification tools and retained the previous
  atlas. Evidence: `work/output/font_0.1.3_verification.json`.

## 0.1.2 — 2026-10-03 (test build, `work/output/SRWMX_EN_0.1.2.iso`)

- Latin glyphs rendered **without the drop shadow** (`SHADOW = False` in `make_latin_font.py`); the
  original Japanese glyphs keep theirs. Each glyph is 1 px narrower; all translated rows still fit.
  Otherwise identical to 0.1.1. Preview: `work/ui/font_harmony_noshadow.png`.

## 0.1.1 — 2026-10-03 (test build, `work/output/SRWMX_EN_0.1.1.iso`)

- **Font switched** from the Arial Narrow Bold prototype to HarmonyOS Sans Condensed (Huawei), Bold
  instance, 15 px. Font file and licence in `incoming/fonts/`; `make_latin_font.py` now reads the font from
  there and supports variable-font instances (`VARIATION`). Licence: free use/redistribution, no
  modification of the font files, and a prominent "uses HarmonyOS Sans" notice is required in the release.
- Lines are ~3% narrower than before with the in-game width table; the prologue (562 rows) and every
  Stage 30 candidate re-checked: 0 overflows. Comparison strip: `work/ui/font_compare_arial_vs_harmony.png`.
- Build content otherwise identical to 0.1.0 (VWF + prologue). Not yet booted in the emulator.

## Unreleased (after 0.1.0)

### 2026-10-03 — Stages 1-30 campaign completed
- Six distinct actual Sol 6.1 Medium translators per stage completed all listed
  numbered routes: 16,092 fresh rows in 241 packets; full assemblies retain
  21,024 stage-local unique rows and every original scene use.
- All coverage, source identity, placeholder, speaker, character, spelling and
  current-font checks pass. Coordinator review fingerprints cover the exact
  final wording and shared contexts; source ambiguities remain documented.
- Stage 30: 680 fresh rows, 839 full rows, 1,116 uses. Only 464/596 shortened
  after initial measured overflow; full drafts and historical fit reports kept.
  Added source-scoped names, Pliny attribution and literal technical labels.
- Saved final completion audit with current font provenance; updated handoff,
  progress and context notes. Integration and in-game testing remain pending.

### 2026-10-03 — Campaign stage29 translated
- Six actual Sol6.1 Medium translators completed363 fresh rows; full530 rows
  and611 scene uses checked. All167 reuse contexts and10 fresh flags reviewed.
- Only58/110 compressed; passive58 preserves the omitted actor after independent
  grammar review. Existing Bright response retained after context review.
- Initial drafts retained; matching fingerprint recorded. Stage30 subsequently completed.

### 2026-10-03 — Preserve immutable speaker labels in checks
- Fixed spelling validation/reconciliation conflicting with source-prefilled
  Galfa Emperor. Prefill equality remains enforced; body spellings still checked.
- Direct complete Stage29 validation passes363 rows after this correction.
- Added source-literal Stage30 field/operation names with provenance flags.

### 2026-10-03 — Campaign stage28 translated
- Six actual Sol6.1 Medium translators completed626 fresh rows in8 packets;
  full802 rows reviewed, including176 reused rows and8 fresh flags.
- Only plain316 overflow compressed. Corrected two exact contextual responses,
  preserving prior owner outputs; clarified activation471 and glossary rank209.
- Initial drafts retained; context fingerprint recorded. Continue stages29–30.

### 2026-10-03 — Stage29 source terminology
- Added three literal terms, retaining source/provenance uncertainty and marking
  the silicone body-coating interpretation as a contextual inference.

### 2026-10-03 — Stage28 activation terminology
- Added source-literal technical command labels and corroborated Incrementum's
  spelling, with explicit limits on English provenance and no added mechanics.

### 2026-10-03 — Campaign stage27 translated
- Six actual Sol6.1 Medium translators completed123 fresh rows in6 packets;
  no compression needed. All146 shared rows and3 fresh flags reviewed.
- Preserved hostile insults/death threats, source allusion and literal radio
  identification provenance; rescue requests and disabled D-1 context checked.
- Initial drafts retained; full checks and matching context fingerprint pass.
  Stage28 underway; continue through30. No new build or sheet posting.

### 2026-10-03 — Stage28 J-Kaiser alias
- Mapped game orthographic variant to existing J-Kaiser glossary spelling,
  corroborated by licensed Good Smile English product text. No mechanics added.

### 2026-10-03 — Campaign completion audit
- Added a read-only audit for six distinct actual translators per stage,
  validated packets, retained drafts/reports/safe copies, unchanged original
  rows/kinds/owners/scene uses, binding-rule hashes and exact review fingerprints.
- Preview and saved audit through26 pass:14,300 fresh rows,18,584 full rows,
  212 packets. Full30 audit will follow completion of remaining stages.

### 2026-10-03 — Campaign stage26 translated
- Six actual Sol6.1 Medium translators completed86 fresh rows in6 packets;
  restored234 original rows. All148 shared rows and3 fresh flags reviewed.
- Only measured dialogue overflow63 compressed; nuclear-threat activation,
  worldwide consequence and timing preserved. Source-short references and
  unfinished plans remain intact; initial drafts retained.
- Context fingerprint recorded; Stage27 underway, continue through30.

### 2026-10-03 — Stage27 radio identification
- Added source-literal Yellow Mountain Squad with explicit unverified English
  provenance; no geographic or formation-history inference.

### 2026-10-03 — Campaign stage25 translated
- Six actual Sol6.1 Medium translators completed199 fresh rows in6 packets;
  restored359 original rows and426 scene uses. All160 shared rows and6 fresh
  uncertainty flags reviewed in original contexts.
- Only measured plain overflow140 compressed; removed added capture sequencing
  and restored contempt91. Alternate capture events and hidden voice preserved.
- Initial drafts retained; full checks and matching context fingerprint pass.
  Stage26 underway, Stage27 started; continue through30. No new build or sheets.

### 2026-10-03 — Stage26 terminology coordination
- Sourced Suruga Bay from Akurasu and official government geography; retained
  source-short Fuji without narrowing the region to city or mountain.
- Preserved broad N2 weapons wording with sourced N2 spelling and explicit
  English compound provenance caveat.

### 2026-10-03 — Campaign stage24 translated
- Six actual Sol6.1 Medium translators completed473 fresh rows in6 packets;
  restored637 original rows. Reviewed164 reused rows in every actual context.
- Compressed only measured overflows33/70/448, preserving ritual astronomy,
  headquarters report and region. Retained cryptic targets and provenance flags.
- Initial drafts preserved; matching context fingerprint recorded. Stage25
  underway; continue through30. No new build or sheet posting.

### 2026-10-03 — Stage25 terminology coordination
- Added official Japanese-backed Data Weapon install commands and source-short
  references, preserving Akurasu full names and English provenance limits.
- Recorded Rom's literal electronic sacred beasts descriptor with official
  Dendoh source; no name expansion or invented mechanics.

### 2026-10-03 — Campaign stage23 translated
- Six Sol6.1 Medium translators completed824 fresh rows in11 packets. Restored
  all1,003 original rows and1,103 scene uses; only overflow666 compressed.
- Reviewed179 reused rows and44 fresh flags, corrected mock-praise titles and
  retained hidden dream voices, symbolic imagery and technical provenance limits.
- Initial drafts preserved; full checks and matching review fingerprint pass.
  Stage24 underway; continue through30. No new game build or sheet posting.

### 2026-10-03 — Stage24 terminology coordination
- Sourced the Zeta recollection's short names/ranks and Earth Sphere to Akurasu;
  retained existing castle-title wording and provisional technique romanization.
  Cryptic Heaven and collective Hakke remain source-dependent.
- Added contextual ki/tanden rendering and Akurasu Gundam Fighter title,
  retaining the explicit GEAR Fighter joke.
- Added Akurasu-backed operation/location/organization wording and literal energy
  compounds. Researched ritual astronomical imagery, preserving source numbers
  and recording contextual inference and licensed-wording limits.

### 2026-10-03 — Stage23 terminology coordination
- Recorded Kaji-scene nickname, departments and First Angel with source-local
  scope; game-specific government affiliation is preserved.
- Excluded source Ryoji from the Ryo nickname scan; no existing translation
  required alteration. Full Ryoji Kaji remains distinct from Ryo/Ryoma.
- Coordinated symbolic/musical wording, literal Contact red alert and unexpanded
  AC recorder with explicit source and provenance limits; preserved hidden labels.
- Added Dead Sea Scrolls, Central Dogma and source technical/musical labels to
  the campaign supplement with references and explicit provenance limits.
- Translation continues; no source identity or mechanism is added by terminology.
- Reused the retained Stage21 worker3 as actual Stage23 worker5 to occupy the
  held concurrency slot; six distinct translators still serve Stage23. Dispatch
  records support explicit actual task names and worker roles.
- Added an exact stage/full-row context override path for reused English replies;
  source/owner/old-English guards preserve earlier drafts and assemblies. No
  override wording is applied until reviewed and saved explicitly.

### 2026-10-03 — Campaign stage22 translated
- Six Sol6.1 Medium translators completed385 new rows in six packets; all552
  original rows and scene uses restored. Only measured overflows69/235 shortened.
- Reviewed167 shared rows and26 fresh flags. Corrected exclusive defense/evasion
  and command-position address; coordinated radio insults and gorilla wordplay.
- Initial drafts retained, checks pass and context review recorded. Stage23 started.
  No new build or sheet posting.

### 2026-10-03 — Stage22 terminology coordination
- Added source-short Gespenst and Zapat, provisional flashback names/callsign,
  official Niigata spelling and coordinated radio-joke/romance wording.
- Recorded the established Zapat exception to Akurasu's alternative spelling;
  independent-name and localization limits remain explicit. Stage22 continues.

### 2026-10-03 — Campaign stage21 translated
- Six Sol6.1 Medium translators completed261 new rows in six smaller packets;
  restored all434 rows and501 original scene uses. No compression needed.
- Reviewed173 shared rows and11 fresh flags, including all scene uses and final
  neighbors. Full checks and matching review fingerprint pass; initial drafts retained.
- Preserved identity ambiguity, source cutoffs, conditional resolve, literal imagery
  and theory provenance. Stage22 underway; no new game build or sheet posting.

### 2026-10-03 — Campaign stage 20 translated; stage21 terminology
- Six Sol6.1 Medium translators completed339 fresh rows in six packets and
  restored all488 stage rows and scene uses. Only measured overflow74 shortened;
  reviewed149 shared rows and18 fresh flags. Full checks and review fingerprint pass.
- Added literal moonlight, source-short Dr. Katsuragi and Super Solenoid/S2 theory
  to the campaign supplement with source and independent-wording limits.
- Stage21 continues with six actual translators. Drafts retained; no new build or posting.

### 2026-10-03 — Campaign stages 18 and 19 translated
- Six Sol Medium translators per stage completed 1,544/532 new rows in20/7
  packets; assembled all1,715/686 rows with original uses restored.
- Stage18 compressed only six measured dialogue overflows; Stage19 required none.
  Reviewed all171/154 shared rows and35/7 fresh flags; final review fingerprints
  match and structural, character, placeholder, spelling and font checks pass.
- Preserved ambiguous labels, slogans, metaphors, hidden identities, battle-event
  alternatives, confessions and paired jokes. Agent meaning/rank corrections
  precede sourced name reconciliation; all complete initial drafts retained.
- Restored approved source-short Dr. Plato in stages2/11/18; full source names
  remain full and earlier review fingerprints renewed. Stage20 underway.
- No new game build or sheet posting.

### 2026-10-03 — Stage 20 terminology additions
- Added descriptive Hyakki mech/soldier and Photon Power reactor/rocket-engine
  compounds using established stems, with explicit independent-label limits.
- Stage 20 translations proceed with six separate worker intervals.

### 2026-10-03 — Stage 19 terminology review started
- Added source-short Beam Searcher, Second Red, bio-pattern, Mishima district,
  Tau and Aen with provenance and scope limits; unsettled English labels remain flagged.
- Stage 19 translators retain full initial drafts and actual-font fit reports.
- Stage 18 rank corrections now preserve the established Ruri and Yurika forms;
  recorded Burr-head's source haircut metaphor and official Zabi family spelling.
- Added source-scoped reversal of earlier Dr. Plato full-name expansion;
  full Japanese names remain full and initial drafts are retained.

### 2026-10-03 — Stage 18 terminology additions
- Added source-derived promotion ranks and Special Duty Second Lieutenant,
  with official Japanese setting references and explicit English mapping limits.
- Recorded Middi's surname address without inventing an academic title, and
  Rom's literal catchphrase with its localization uncertainty retained.
- Added source-short aliases, Little Baam, Iwato, calculation unit, colony names
  and the recurring coup slogan with scope/provenance notes. Approved Dr. Plato
  short body references now pass glossary validation without expanding the source.
- Stage 18 translation packets continue; full drafts and measured fit reports remain available.

### 2026-10-03 — Campaign stage 17 translated
- Six Sol Medium translators completed 788 new rows in ten separate packets;
  assembled all 958 rows with every original use. All initial/final rows fit;
  no compression required. Reviewed all 170 reused rows and 28 fresh flags.
- Preserved hidden identities, branching endings, source poetry, wordplay and
  opaque metaphors; agent review restored a complete Ruri declaration and removed
  added noun epithets/titles. Full initial drafts remain available.
- Added sourced Gundarium alloy, myth reference and transparent Nadesico labels
  with explicit limits. Stage 18 underway; Operation Maelstrom, Salem Medal and
  Folia Esto sourcing added. Approved Dr. Plato short speaker alias retained.
- No new game build or sheet posting.

### 2026-10-03 — Campaign stage 16 translated
- Six Sol Medium translators completed 562 new rows in eight separate packets;
  assembled all 713 rows with every original use. Three measured dialogue overflows
  compressed; all final rows fit and initial drafts remain available.
- Reviewed all 151 reused rows and five fresh flags. Unnamed referents, source
  allusions, literal epithet and affiliation provenance remain explicit.
- Added sourced geography, navigation stars, Minovsky particles and White Devil;
  Federation Space Force remains transparent source wording with licensed-label limit.
- Stage 17 underway; Hangzhou Base and official Gundarium alloy naming added.
  No new game build or sheet posting.

### 2026-10-03 — Campaign stage 15 translated
- Six Sol Medium translators completed 865 new rows in eleven separate packets;
  assembled all 1,039 rows with every original use. Two measured overflows compressed,
  preserving boarding deadline/action and dock-ship intelligence; all final rows fit.
- Reviewed all 174 reused rows and nine fresh flags. Broken radio fragments,
  hidden references, dialect/wordplay and terminology provenance remain explicit.
- Agent meaning review restored deliberate cutoffs and removed added titles/insult.
  Source-scoped name scripts restored Harry, Oyakata-sama and Rom Stol afterward;
  original drafts, full Hari Makibi and speaker Hari retained.
- Stage 16 underway. Added sourced geography and short Gundam aliases, with a
  provisional Heavenly Sword, Peerless Blade epithet. No new build or sheet posting.

### 2026-10-03 — Stage 15 review and terminology
- First 560 fresh lines translated; no measured overflow in those seven packets.
  Review corrected an added insult and is restoring a deliberate cutoff and
  removing decorative honorific titles. Initial drafts remain available.
- Added sourced Scramble Turn, Baam War and Aoi Report entries with explicit
  limits on independently licensed English wording. Extended the preview-first
  nickname tool to preserve spoken Harry versus full Hari Makibi and speaker Hari.
- Remaining stage 15 packets continue with the same six actual translators.
  No new build or sheet publication.

### 2026-10-03 — Campaign stage 14 translated
- Six Sol Medium translators completed 345 new rows in six packets and assembled
  all 502 rows. One measured briefing overflow compressed; all final rows fit.
- Reviewed all 157 reused rows and six fresh uncertainty flags. Preserved hidden
  referents, unfinished defenses, activation labels and distinct Earth/Moon choices.
- Added official-source File Load provenance, distinct from saving and installation.
  Retained menu breaks and every original use. Initial drafts remain available.
- Stage 15's Earth/Space routes underway in eleven packets; King Fleed's source
  designation added with an explicit English-provenance limit. No new game build.

### 2026-10-03 — Campaign stage 13 translated
- Six Sol Medium translators completed 375 new rows in six packets and assembled
  all 536 rows. One measured transmission overflow compressed; all final rows fit.
- Reviewed all 161 reused rows and fourteen fresh uncertainty flags. Preserved
  Quon's cryptic imagery, inferred referents and source-literal terminology.
- Added scoped RahXephon location/nickname/souvenir/system entries with provenance
  limits. Removed one decorative Rikudo honorific after meaning review; fixed the
  name tool's handling of a short canonical name within an old longer form.
- Stage 14 underway; original drafts and scene uses retained. No new game build.

### 2026-10-03 — Campaign stage 12 translated
- Six Sol Medium translators completed 235 new rows in six packets and assembled
  all 383 rows. Every initial and final row fits; no compression required.
- Reviewed all 148 reused rows and eleven fresh uncertainty flags in context.
  Hyakki wordplay, the sisters' incomplete comparison and terminology provenance
  limitations remain explicit. Verified source-short Yousaiki and amplifier aliases.
- Stage 13 underway; initial drafts and source uses retained. No new game build.

### 2026-10-03 — Campaign stage 11 translated
- Six Sol Medium translators completed 545 new rows in seven separate packets;
  assembled all 710 rows. All final rows fit, with one measured overflow compressed.
- Reviewed all 165 reused rows and thirteen fresh uncertainties. Hidden identities,
  unfinished comparisons and context-sensitive actor choices remain source-dependent.
- Added sourced Nadesico aliases, Kyoto ceremony names and provisional fictional
  labels; reconciled canonical Gryps Conflict after meaning review. Source-short
  Medius and Reppu member address are retained without premature identity expansion.
- Stage 12's six workers underway. Added source-equivalent Getter Ray amplifier
  naming and a preview-first fixed-spelling tool; preserved initial drafts. No new build.

### 2026-10-03 — Campaign stage 10 translated; nickname reconciliation
- Six Sol Medium translators completed 337 new rows in six packets and assembled
  all 489 rows. One measured objective overflow compressed; all final rows fit.
- Reviewed 152 reused rows and four fresh uncertainties against original uses.
  Retained interrupted adult-museum allusion and Mazinger wordplay/identity limits.
- Added sourced Ryo nickname and scanned all 30 fresh sources plus prologue.
  Corrected five Stage 2 final lines and two legacy assembly copies, preserving
  drafts and original prologue/build. Rechecked propagated names and renewed
  already completed context-review fingerprints. Added preview-first name tool.
- Stage 11's six workers underway; added sourced geography/event labels and
  explicit uncertainties for fictional temple/plan naming. No new ISO build.

### 2026-10-03 — Campaign stage 9 translated
- Six Sol Medium translators completed 262 new rows in six packets and assembled
  all 413 rows. Every initial/final row fits; no compression required.
- Reviewed all 151 reused rows and eight meaningful fresh uncertainties against
  original uses. Hidden identities, 5A and unfinished comparisons remain unexpanded.
- Added Akurasu-backed Fossil Beast/Reiko Hibiki/Schwarz Bruder mappings, with
  sourced character profiles. Applied existing Star of Ra Mu spelling consistently.
- Stage 10 underway with six workers. No new ISO build.

### 2026-10-03 — Campaign stage 8 translated
- Six Sol Medium translators completed 1,074 new rows in fourteen packets;
  assembled all 1,239 rows. Every final row fits; five measured overflows compressed.
- Reviewed all 165 reused rows and meaningful fresh uncertainties. Agent corrections
  restored instant attack timing and an any-attack loss trigger; initial drafts retained.
- Added sourced Eva equipment, geography, character aliases and literal commands;
  retained wordplay and unestablished English terminology notes. Review aid can now
  display finished raw packets while a stage is pending, excluding safe copies.
- Stage 9 finishing and stage 10 started. No new ISO build.

### 2026-10-03 — Campaign stage 7 translated
- Six Sol Medium translators completed 628 new rows in eight packets and assembled
  all 785 rows. Every final row fits; two measured overflows were compressed.
- Reviewed all 157 reused rows and meaningful fresh uncertainties in original
  contexts. Preserved Gozen alias, concealed relationship self-correction, MA...
  cutoff and exact Star Era 4085 rather than adding unspoken identities/actions.
- Added sourced campaign terms and started stage 8's six workers. No new ISO build.

### 2026-10-03 — Campaign stage 6 translated
- Six Sol Medium translators completed429 new rows in six packets and assembled
  all582 rows. Every final row fits; one measured mission-objective overflow compressed.
- Reviewed153 reused rows and retained three postbattle interpretive notes with
  original context. Added sourced Nasu Highlands/Silver and contextual acronyms/jokes.
- Started stage7 with six workers in waves. No new ISO build.

### 2026-10-03 — Campaign stage 5 translated
- Six Sol Medium translators completed 315 new rows in six packets and assembled
  all 482 stage rows. Every final row fits; one measured overflow was compressed.
- Reviewed all 167 reused rows against original uses, including the shared autograph
  sequence. Retained open-ended protagonist thought and literal radio/minion labels.
- Added Akurasu-backed Raizo Kasshu and location names, and original-context review
  aid. Stage 6 underway. No new ISO build.

### 2026-10-03 — Campaign stage 4 translated
- Six Sol Medium translators completed 618 new rows in eight packets; assembled
  all 765 stage rows. Every final row fits; only one measured overflow compressed.
- Reviewed 147 reused rows against original contexts, retained fixed title and
  two wordplay limitations, and recorded exact review fingerprint. Added source
  nickname and stable literal term conventions. Stage 5's six packets underway.

### 2026-10-03 — Campaign stage 3 translated; six-worker short stages
- Completed stage 3's 787 new rows in ten packets and assembled all 939 rows.
  Every final row fits; two measured overflows were compressed. Source ambiguities
  and technical-name provenance remain explicit in drafts/reports.
- Reviewed reused contexts in stages 1-3 and recorded wording/use fingerprints.
  Retained fixed Oyakata-sama per main glossary; added source-backed cameo names
  and literal technical labels. Stage 4 is underway.
- Split untouched short stages into six smaller nonempty assignments, retaining
  the same source rows and owners. Queue now has 241 packets; interval-aware
  checks preserve exact coverage and the 80-row maximum. No new ISO build.

### 2026-10-03 — Campaign stages 1 and 2 translated
- Six Sol 6.1 Medium translators per stage completed 1,492 new rows in 20 packets.
  Assembled 873/1,068 full stage rows with original scene uses; retained initial
  drafts, decision reports, source uncertainties and pending shared-context review.
- Coverage, placeholders, characters, font fit and fixed spellings pass. Only
  two stage 2 measured overflows required compression; no stage 1 compression.
- Sourced supplemental campaign terms and scoped Fury's Spirit Command alias
  away from the unrelated alien civilization. Started stage 3. No new ISO build.

### 2026-10-03 — Stages 1-30 Sol Medium campaign started
- Prepared all numbered stages 1-30, including route branches, for Sol 6.1 Medium.
  Linked exact-source repeated rows and finished prologue lines while preserving
  full Japanese context, event order, and every scene use for final assembly.
- Saved rule snapshots and a durable six-worker queue: 16,092 new rows in 215
  assignments of at most 80 rows. Started the first stage with three concurrent
  translators; six logical workers run in waves under the session slot limit.
- Added preview-first guarded source preparation and campaign documentation.
  Numbered mission conditions retain plain-row line breaks. No new ISO build.

### 2026-10-03 — Sol 6.1 effort comparison
- Completed fresh translations of all 376 Stage 30 Space rows at Low, Medium, High and
  XHigh effort in 20 independent contexts; recorded model/effort settings were verified.
  Initial full drafts are preserved, with only measured overflow compressed.
- All four candidates pass final fit, placeholder, character, speaker and source-backed
  spelling checks. Reported uncertainties remain available for human wording review.
- Posted four effort columns H:K and 1,044 notes to the user's Translation Test 3 sheet
  `16nyBAPVH1OSQdYo8qMxxqmS5YtceGeK45DZt9prjuWQ`. Original tab id 0 is retained;
  all 1,528 candidate occurrences, notes, reviewer controls and preserved cells were read
  back. Read-only exported layouts, longest dialogue and longest note were inspected.
- Verified row 357 technical identifiers preserve exact source game bytes in ASCII form;
  identical clarification went to each effort level. Low/Medium report-only follow-ups
  left bodies/drafts unchanged and are included in measured usage.
- Saved four-way CSVs, 48 verified safe JSON copies, metrics, shared protocol, input/byte
  audits, token counts and `docs/stage30s_sol_effort_comparison.md`. Standard credit
  estimates: Low 32.82, Medium 36.32, High 46.62, XHigh 70.78, excluding coordination.
- Extended the exporter and added guarded empty-tab posting and session-usage tools.
  Glossary, previous comparison sheets and build 0.1.0 are unchanged; no game insertion.

### 2026-10-03 — Translator usage audit
- Recovered the final cumulative token counts for 40 OpenAI translator contexts across eight
  candidates, including the updated-rules rerun; coordinator usage is excluded.
- Identified the historical Codex-session candidate as Sol 6.1 / High effort. Sol overrides
  used Low; Astra, Luna and Terra used Medium. Corrected earlier effort/identity uncertainty
  in the reports and handoff, with dated clarification on the original protocols.
- Saved `docs/stage30s_translator_usage.md` and local metadata-only audit/summary files with
  Standard credit-equivalent estimates from published rates. Actual billed credits and
  subscription allowance consumption are not established. Sheets, translations and build
  0.1.0 are unchanged.

### 2026-10-03 — OpenAI retranslation under updated rules
- Completed all 376 rows independently with Sol 6.1, Astra 6 and Terra 5.6 under the current
  `BASE_RULES.md` and `TRANSLATOR_BRIEF.md`, tagged `sol61r2`, `astra6r2`, `terra56r2`.
  Luna is excluded at the user's request. Earlier comparison files remain historical records.
- The target is the user's new "Translation Test 2" spreadsheet. Existing Opus/Sonnet/Fable reruns,
  reviewer cells and the Prompt tab were retained and verified unchanged. Luna was already absent
  in that destination and is excluded from the completed six-candidate comparison.
- All rerun translators receive event boundaries/repeat context, matching the new Claude runs.
  Shared instructions are saved in `docs/model_comparison_protocol_r2.md`; input hashes are local.
- All three candidates fit, with intact placeholders, source speakers and row counts. Raw spelling
  findings remain: Sol/Terra row 287 (Jamitov Hymem/Hymen), Terra row 308 (Guiltor/Guiltorre).
  Three source-backed automated notes flag them separately from translator notes; glossary unchanged.
- Posted columns K:M and 719 notes (716 translator notes plus three checks). Verified all 1,146 new
  translation cells and preserved existing values, formatting, validation, notes and unrelated tabs.
  Read-only exported layout previews were inspected, including the longest new dialogue/note.
- Extended the in-place sheet updater for explicit destinations and unrelated-tab preservation, the
  exporter for six updated-rules candidates, and the checker for source-backed review variants.
- Saved six-way CSVs, metrics, input/rule snapshots, summary, 36 verified safe JSON copies and the run
  report `docs/stage30s_updated_rules_openai.md`. Build 0.1.0 remains unchanged.

### 2026-10-02 — Stage 30 re-run under the new rules (Opus 5.5, Sonnet 5.5, Fable 5.1)
- All 376 Stage 30 Space rows translated again by three models (tags `opus2`, `sonnet2`, `fable2`;
  no Haiku) in 15 fresh contexts under the current `BASE_RULES.md` / `TRANSLATOR_BRIEF.md`. New for
  this run: translators were given `stage30s_order.json` (event boundaries, repeated lines) and were
  not allowed to open any earlier Stage 30 translation.
- Checks (`tools/check_translation.py` plus an independent pass): 376/376 rows per model, every row
  fits 3 lines × 352 px, no unsupported characters, placeholders intact, no old spellings.
- Posted to a new review sheet ("Translation Test 2", tabs `Stage 30 Space` and
  `Stage 30 Space notes`): 382 play-order lines, 327 translator notes. The sheet's existing `Prompt`
  tab was not touched. The first sheet and its nine candidates are unchanged.
- Translator working files that had been left in the script folder were moved to the ignored
  `work/build/stage30s_rerun_scratch/`. Commit-safe copies refreshed with `strip_jp.py`.
- Not inserted into a build; 0.1.0 is unchanged.

### 2026-10-02 — New translation rules in BASE_RULES.md
- Added five rules adapted from LinguaGacha's English prompt template (reworded): one row in / one row
  out, spoken register, a two-step context/decisions check per row, translate what the player reads and
  leave what the game reads, no softening. The template's pronoun rule was already covered.
- The "incomplete line stays incomplete" rule is scoped to row boundaries and deliberate fragments, so
  it does not override restoring a subject or verb that Japanese grammar drops.
- `TRANSLATOR_BRIEF.md` points to `BASE_RULES.md` for these rules instead of repeating them.
- The instructions used by all nine existing Stage 30 candidates are kept as `TRANSLATOR_BRIEF_v1.md`
  and `BASE_RULES_v1.md` in `work/translation/en/script/`. No translation was re-run; the review sheet
  is unchanged.

### 2026-10-02 — Sol 6.1, Astra 6, Luna 6 and Terra 5.6 comparison
- Completed independent 376-row translations for each requested model in 20 fresh contexts, with
  full first drafts, final raw slices and context/uncertainty reports preserved.
- All rows fit. Luna and Terra each retain one raw glossary mismatch in row 57 (Galfa/Gulfer),
  recorded in checks and explicitly labelled automated review notes; no cross-model corrections.
- Added four columns M:P to the existing review tab and 222 notes (220 translator entries plus two
  checks). Verified all 1,528 new translation cells and notes, and unchanged existing values,
  formatting, validation and cell notes. Nine candidates are now available for review.
- Added `tools/update_review_sheet.py` (preview and verified in-place posting),
  `tools/export_model_comparison.py` (nine-way exports and safe copies), and a comparison mode in
  `tools/check_translation.py` that retains content errors for review.
- Saved nine-way CSVs, a machine-readable summary and 48 new commit-safe copies. Documented the
  run in `docs/model_comparison_protocol.md` and `docs/stage30s_openai_comparison.md`. Build 0.1.0
  remains unchanged; Stage 30 has not been inserted.

### 2026-10-02 — Published Codex comparison to the review sheet
- Added `Codex (OpenAI session)` to the existing `Stage 30 Space` tab in place: 382 play-order
  occurrences covering all 376 translated rows. Appended 123 Codex notes to the existing notes tab.
- Verified every posted translation and note, and preserved all existing candidate/reviewer cell
  values, formatting, validation, and cell notes. Existing tabs and their IDs were retained.
- Used the handoff's service-account access because the Google Drive connector was signed out;
  credentials remain outside the project. Saved a pre-update snapshot and verification result in
  ignored `work/output/`. No ISO or release version changed.

### 2026-10-02 — Independent Codex Stage 30 translation
- Completed all 376 Stage 30 Space rows in five fresh translation contexts, preserving full drafts
  and final raw slices under the `codex` tag. Two rows required fit compression; 37 rows have flagged
  uncertainties.
- Added `tools/check_translation.py`: read-only preview, exact slice/completeness checks, supported
  characters, placeholders, glossary speaker names, known old spellings, and actual-kind text fit.
  All rows pass; the linked phrasing in rows 190/334 remains a human review item.
- Saved local five-candidate comparison and notes CSVs in `work/output/`, plus merged translation,
  detailed checks and 12 Codex-only commit-safe copies using the `strip_jp.py` cleaner.
- Documented methodology, layout limits and review items in `docs/stage30s_codex_review.md` and
  updated the handoff. Google Sheet and build 0.1.0 were not changed.

### 2026-10-02 — Stage 30 model comparison, handoff
- Stage 30 (Space route, 376 lines) translated independently by Opus 5.5, Sonnet 5.5, Haiku 4.5 and
  Fable 5.1; posted to the review Google Sheet (tab "Stage 30 Space") in play order with model names as
  columns. Not inserted into a build.
- New tools: `play_order.py` (play order and map events from script commands), `post_sheet.py`,
  `strip_jp.py` (commit-safe copies without Japanese script), `extract_iso.py`.
- `.gitignore` added: Japanese script stays local (rule recorded in AGENTS.md).
- `docs/HANDOFF.md` written for the next agent (adding OpenAI models to the comparison).

## 0.1.0 — 2026-10-02 (test build, `work/output/SRWMX_EN_0.1.0.iso`)

- **Variable-width font**: all 8 text sites in BOOT.BIN patched; Latin letters, digits and punctuation
  redrawn in the font atlas (`docs/vwf.md`). Japanese text is unchanged.
- **Prologue translated** (562 lines: opening scene, prologue map and after-scene, both routes) and
  inserted. Lines are wrapped by the build to 3 lines × 352 px.
- New tools: `vwf_patch.py`, `make_latin_font.py`, `textfit.py`, `export_rows.py`, `merge_slices.py`,
  `build_patch.py`, `ppsspp_dbg.py`, `boottest.py`, `post_sheet.py`.
- Verified in PPSSPP 1.20.4: boots, prologue dialogue shows in English (`work/ui/`).
- Known gaps: speaker names that come from name placeholders, the opening narration, menus and every
  other stage are still Japanese. The Latin font is a prototype (not yet an open-licensed font).
  Not tested on real hardware.

## Unreleased (pre-0.1.0)

### 2026-10-02 — Stage map
- Found the script index in BOOT.BIN (name table at 0x27D3A8, sector table at 0x27CA20). All 203 SRWL
  blocks in MAP_ADD.BIN now have their scene name and stage: 70 map scripts and 130 before/after scenes,
  verified against the akurasu MX Portable flow chart's victory conditions.
- New tool `tools/stage_map.py` writes `work/source/stage_map.json`. Documented in `docs/stage_map.md`.
- Found the hidden stage 「心」を蝕むもの (`s0570`) and a probably unused map (`s0760`, scenes `i076a/b`, `i063b`).

### 2026-10-02 — akurasu.net as main term source
- New rule (AGENTS.md): akurasu.net is the main source for terms.
- `tools/akurasu_terms.py` downloads the akurasu SRW MX pages (`work/glossary/akurasu/`) and parses them into
  `work/glossary/akurasu_terms.json` (485 terms). `work/glossary/akurasu_aliases.json` maps akurasu's Japanese typos to game keys.
- `tools/merge_glossary.py`: priority is now decision > akurasu > higher section > owner group. Added suffix
  matching (Lv/+/(n)), single-pass name rewriting, and quote-only rewriting for system terms. Generic characters
  sharing a name (公安 A/B, the ??? entries) are kept apart by their reading.
- Glossary: 564 entries now sourced from akurasu, plus 27 new system terms (parts). Library text rewritten in 240 fields.
  See `docs/glossary_decisions.md`.

### 2026-10-02 — Glossary + Library translation
- Decoded the STATIC2_ADD.BIN database (`docs/static2_format.md`): name table `Strg`, row table `Sent`,
  library indexes `Xunt`/`XPlt`, Unit/Pilot/Weapon records, and the links between them
  (Unit +84 / Pilot +166 = library entry).
- New tools: `tools/static2_extract.py` (exports names and library to `work/source/`),
  `tools/make_batches.py` (splits work by series), `tools/merge_glossary.py` (merges, reconciles names, checks).
- Glossary built by 4 research agents (one per series group A–D), merged into
  `work/glossary/glossary.json`: 22 series, 274 characters, 260 units, 382 weapons, 696 terms.
- Library translated to English: 248/248 robot entries and 264/264 character entries
  (`work/translation/en/library.json`). Not yet inserted into the game; rows still need re-wrapping
  once the font width is decided.
- Name conflicts between groups resolved (`docs/glossary_decisions.md`); 74 fields fixed by script.

### 2026-10-02 — ISO analysis
- Analysed the ISO for Japanese text; report in `docs/japanese_text_report.md`.
- Added tools: `tools/sjis_scan.py`, `tools/srwl_dump.py`, `tools/tx48_dump.py`.


### Translation terminology correction (2026-10-04, unpublished)

- Corrected thirty final fresh ranked Bright addresses across stages 1–36
  to Akurasu Captain Bright/Captain Bright Noa. Every corrected line fits;
  full initial drafts and source records are preserved. Previous Colonel
  assertions in packet reports are explicitly superseded.
- Added character-specific rank guidance and refreshed affected exact review
  fingerprints. Existing release tags and game images remain unchanged.


### Translation progress: stage 37 (2026-10-04, unpublished)

- Completed and reviewed all 727 fresh rows / 916 full rows / 1,043 scene uses
  with six distinct Sol 6.1 Medium translators and ten preserved packets.
- All drafts and final lines fit without compression; all 21 fresh flags
  and every reused scene context reviewed, including defeat registrations.
- Added scoped EVA/Geofront compounds and source geography with explicit
  provenance limits. Corrected one final Toji spelling, retaining full draft.
- Stages 31–37 total 4,822 fresh / 6,085 full rows. These later translations
  are not yet inserted in a local ISO. Stage 38 translation has started.
