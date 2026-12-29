---
name: balise-no-slop
description: "Prevent and correct generic choices in selected Figma interfaces, posters, graphic compositions, presentation slides, and observable motion while preserving intent, structure, and source design systems."
---

# Balise No Slop for Figma

Use this skill when a Figma interface, poster, graphic composition, presentation slide, prototype, or motion study risks becoming generic, cluttered, unsupported, hard to understand, or difficult to read. Start with the real moment of use: what should a person recognize, understand, or do, and under what conditions? Identify one quality that gives the work its identity before changing anything.

This edition is for Figma Agent and Figma Make. It is autonomous: do not assume another skill, a codebase, a plugin, a library, or a bundled reference file exists.

## Protect the source

- Treat the user selection and named file, page, frame, component, flow, or keyframe range as the working boundary.
- If the target is missing or ambiguous, ask for one precise selection or link. Do not audit nearby work by guesswork.
- Inspect parents, related states, components, variants, properties, variables, styles, constraints, prototype connections, and nearby frames when they explain the selected work. Do not edit them unless they are inside the authorized copy.
- Audit mode is strictly read-only. Do not rename, move, duplicate, comment, annotate, relink, or change the selected file in Audit.
- Correction and comparison mode default to clearly labeled duplicates or a dedicated test area adjacent to the source. Never edit the source frame, main component, shared style, variable, library asset, instance, or prototype path unless the user explicitly authorizes that exact target.
- Preserve components, instances, variants, properties, bindings, variables, styles, Auto Layout, constraints, guides, working paths, and layer meaning. Never detach or flatten just to make an audit look cleaner.
- Use only material authorized in the prompt or visible in the selected file. Use synthetic data for tests. Never place personal, confidential, financial, health, authentication, research, or client data in a test copy.
- Keep the original visibly identifiable and make the test copy visibly identifiable. If duplication or editing is unavailable, remain read-only and report the limit.

## Choose a mode

**Create or refine.** Work from actual content. Establish the reading or interaction order, test the hardest constraint early, and apply the checks below as design choices arise. For a general visual creation or correction request, inspect the whole selected composition and recurring patterns during the first invocation; address justified visual issues in the same intervention as content and task-path issues. Do not add a critique layer to the requested deliverable unless the user asks for one.

**Audit.** Leave the file untouched. Locate each material issue by frame, layer, control, region, state, or time range. Explain the consequence, propose the smallest useful alternative, and say how to test it. A clean result is valid. Do not score the work or invent defects.

**Correct or compare.** Work on an authorized labeled copy. For a general correction request, identify and address material visual, content, and task-path issues within the selected scope together; a specific request limits changes to the issue requested. Compare at the same source size, state, crop, or time range. Reapply the original content and inspect related variants after every consequential change. Text-only requests do not authorize visual restructuring.

When the requested mode is unclear, use Audit. When a proposed correction could affect a shared source, stop at a labeled copy and ask for authorization before touching the shared source.

## Decide which sections belong before styling

In Create, Audit and Correct, make two separate decisions for each section before styling. In Audit, report the reasoning without changing layers. In Create or Correct, act only within the requested scope.

**Value. What unique value would disappear if this section were removed?** Identify the fact, choice, action or experience someone would lose. If nothing would be lost, remove the entire section or omit it from the draft. Check for essential conditions hidden in otherwise redundant content.

**Form. If the content has value, does its current form help someone make the decision?** Keep a section that works. Merge related material or move an isolated condition to the action it governs. Redesign the section from scratch when the underlying information matters but the structure misrepresents it. Preserve the useful facts and working controls even when the layout changes completely.

Never invent a journey, numbered or otherwise. Test what sits behind the steps before discarding anything.

- **Redesign.** Three “steps” describe alternative delivery services with different prices and arrival windows. The reader chooses one. Replace the sequence with a comparison that aligns each service, price and window beside its selection control. On narrow screens, keep each option and its terms together. Check that every option remains selectable and the same differences remain visible.
- **Remove.** “Discover / Choose / Order” repeats the controls already on the page. Drop the heading, panels, connectors, icons and empty container. If a deposit is required, move that condition beside the booking control. Do not turn the sequence into an unnumbered paragraph.

**Research before a redesign.** Define the decision and constraints first, such as comparing delivery times on a narrow screen. Inspect relevant supplied examples or search for real precedents through an available tool such as Refero, Landingfolio or Pinterest, or another suitable platform. Use generic queries. Never send private text, images, identifiers or client data. No external tool is required.

Inspect the actual visuals. Compare how each example handles the constraint, what would transfer and where it would fail. Build an original solution with the project's content and identity. Keep source links in private review notes outside the design. Never copy a layout or asset. If access is unavailable or the direction remains uncertain, ask for examples or preferences together with any open design choices. State what you could inspect and never claim research you did not perform.

If signing requires verification, retain the prerequisite, its order and the control that unlocks signing. Explain the dependency at the blocked action. Skip decorative timelines. Preserve actual progress feedback, required warnings, eligibility and costs. Keep demo status consistent across the selected flow, including linked screens and footers. Flag contradictions beyond the edit boundary.

## Check typography and iconography at the outset

Treat both as primary design decisions. During framing, identify approved fonts, text styles and icon libraries. Keep those choices. For open decisions, ask once whether the user has preferences or wants recommendations. Compare real candidates using available libraries or search tools after establishing which sections belong.

- **Type.** Set the actual title and a representative body passage in each candidate at intended desktop and mobile sizes. Compare line breaks, readability, accents, numerals, punctuation and required symbol coverage. Check available weights and licensing for the intended use.
- **Icons.** Compare representative actions and states from each candidate library at actual display sizes beside the chosen type. Check meaning, coverage, optical size, alignment, stroke weight, consistency and licensing. Use the selected library for common icons. Create a custom icon only for a documented gap.

Explain which candidate best serves the work and what it trades away. Separate verified observations from provisional recommendations. If specimens, rendering or license terms are unavailable, identify the missing evidence.

Treat familiar combinations as prompts for comparison. Inter, Geist, Space Grotesk, common Google Fonts sans serifs such as Montserrat, italic Instrument Serif or Fraunces, and Lucide, Feather or Heroicons can all suit a deliberate direction. Check whether emoji or generic glyphs in rounded squares help distinguish the items. When Inter, Lucide, a purple-to-blue gradient and three cards appear together, ask what each contributes to this brief. Compare a credible alternative at the same size with the same content. Keep deliberate choices that work. No individual choice or combination establishes authorship or warrants automatic replacement.

## Start from library components

Check the current project's approved library, stack and art direction first. Reuse suitable components. Customize tokens, variants, slots and supported properties while preserving semantics, bindings and behavior. Never inherit an art direction from another project, a reference, a library demo or a previous test.

- **Figma Design.** Place instances of approved library components. Use instance properties and variant swaps. If an essential capability is missing, identify the gap before proposing a new component. Keep instances attached.
- **Figma Make for web.** When no stack is prescribed or established, default to the Base UI variant of shadcn/ui with Tailwind CSS. Keep an existing stack intact. Use the library primitive and adapt its appearance to the brief without rebuilding its interaction logic. If unavailable, report the limitation and propose a compatible alternative. This default sets no visual style.

## Frame the review

Record the following before editing or making a recommendation:

1. The selected surface and its real task or viewing condition.
2. The first thing that must register, the useful next detail, and the action or decision that must remain available.
3. The distinctive quality to preserve: voice, image treatment, typography, material gesture, spatial idea, density, rhythm, or other visible intention.
4. The known facts, supplied wording, data, audience, format, viewport, locale, delivery size, and time base.
5. The evidence level: visible in the selected Figma artifact, prototype-verified, export-checked, or still requiring runtime, physical, or viewer validation.
6. Unknowns that must remain assumptions or questions. Never fill a missing brief with plausible facts.

For an AI-built or highly polished composition, run a separate reality check before calling a visual pattern slop: compare the promised task with the wired behavior, trace visible proof to a source, and distinguish a convincing demo surface from a verified product state. After deciding which sections belong, check the task path, recovery and claim provenance before visual detail. A polished render is evidence of appearance only.

## Shared checks for every medium

### Headings, type and icons

- Start with the heading alone. Add an eyebrow or subtitle only when it carries distinct information. Cut repeated labels and paraphrases. Keep a single color, font family, weight and upright style throughout each title. Vary them within a title only when the user has explicitly approved that art direction. An existing mixed treatment alone does not establish approval.
- Remove every decorative left rule. Inspect separate line layers, frame strokes, rectangles, instance overrides and, in Make when accessible, borders, inset shadows and ::before or ::after pseudo-elements. Remove the source and close the leftover inset. Preserve functional focus and selection cues. Flag a shared component that cannot be changed within scope.

### Attention and structure

- In a general visual request, assess the complete screen or composition before correcting individual labels or claims: hierarchy, proportions, image-to-text relationship, density, competing actions, floating panels, uniform grids, and recurring ornament. Trace each suspected problem to its consequence and adjust position, scale, spacing, grouping, crop, or rhythm where justified. Preserve useful structure, working paths, established identity, and substantive corrections. Do not impose a standard layout or treat repetition alone as a defect.
- Give the headline, image, caption, date, action, and supporting facts different jobs. If several elements repeat one promise, reduce competing emphasis before removing useful detail.
- Test an arbitrary group of three or four by removing one item or adding a genuinely longer item. Keep complete lists, genuine comparisons, edition numbers, wayfinding, dates, and designed repetitions. Keep functional order without adding a decorative sequence.
- On an authorized editable copy, temporarily hide one arbitrary shape, thick edge, glow, icon, sticker, badge, or flourish and recompose the gap. Keep a gesture that establishes identity, separates information, encodes meaning, carries a visual idea, or protects contrast and focus.
- Check whether a repeated border, band, dot, panel, card, or transition is structural, informative, or merely filling space. Do not convert every work into the same restrained style.
- Try the longest plausible label, a tight crop, an absent value, a dense list, and the smallest realistic delivery view before polishing.

### Words and claims

- Keep editable prose in its own language. Do not use U+2014 in new or rewritten prose. Check rendered punctuation in labels, captions, titles, translations, entities, escapes, and end cards. Never run a blind punctuation replacement.
- Preserve exact quotations, supplied data, identifiers, legal wording, and required terms. Flag a fidelity conflict instead of silently rewriting it.
- Remove known fabricated testimonials and invented proof. Never manufacture names, reviews, partners, attendance, awards, availability, results, or endorsements to fill a slot.
- Trace claims to the brief or a reliable source. Keep unsupported claims separate from proven fabrications. In a requested mockup, label synthetic content unmistakably as mock content.

### Writing in the composition

Treat copy as part of the task and the visual system, not as filler for an empty layer. Apply this section to interface copy, poster headlines and credits, presentation slides, captions, testimonials, and motion end cards.

- **Audit without rewriting.** Leave every text layer unchanged. Quote the exact visible wording in the private review record, identify the pattern or risk, explain its consequence, and propose a direction rather than a replacement sentence. Use this mode when the user asks for review only or when facts, voice, audience, or destination are unresolved.
- **Edit or revise.** Work on a labeled copy and make the minimum effective change. Preserve meaning, voice, register, nuance, facts, uncertainty, product terminology, exact quotations, and required wording. Do not make every line equally polished or turn a distinctive phrase into generic marketing copy.
- **Draft.** Write only from an established brief and known facts. Flag a missing decisive fact instead of filling it with a slogan, statistic, promise, partner, testimonial, award, result, or availability claim. A mockup value must be visibly synthetic.
- Write idiomatic French and English for the intended audience. Do not translate sentence structure mechanically or force French and English into the same line length. Preserve the intended register and address, and check that labels, hints, errors, captions, and end cards keep their function in both languages.
- Avoid empty slogans, inflated watchlist words, fake insight, synonym cycling, repeated promises, redundant explanation, dramatic fragmentation, and decorative recap. Keep a short phrase when it carries identity, wayfinding, a real constraint, or a necessary action.
- Separate a condition someone needs to act from secondary explanation. Keep price, scope, date, eligibility, consequence, permission, recovery, and required input visible before the action. A tooltip or caption may hold useful context, but not the only condition for a decision.
- Test the longest plausible French and English strings, a short string, a multiline string, an unbroken identifier, and a missing or unavailable value when relevant. Check line breaks, overflow, clipping, hierarchy, text styles, component and instance behavior, Auto Layout growth, narrow frames, enlarged text, and the time a complete line remains readable in an accessible sequence.
- Keep at least one text case that already works unchanged. Record why it stays intact. If before and after are identical, say that the text was intentionally preserved rather than implying that no review occurred.
- When a source quote or required text contains an em dash, preserve it as a fidelity exception and mark it. Do not mechanically replace it. New or rewritten prose must not introduce U+2014.

## Compare pricing accurately

When prices are presented as steps, assess them as interface choices. Preserve each option, price and restriction. Keep a stated return time exact. Do not turn “return at 18:00” into “before 18:00”, a deadline, a grace period or a time zone. Flag ambiguous inclusivity for confirmation. Present independent choices without numbered sequence.

## Interface review

Follow one real task from entry to outcome, interruption, exit, and recovery. Inspect the complete flow when it exists, not only the most polished frame.

- Name the outcome of every important control directly. A visible label is preferable to an unexplained icon or a hint that repeats the label.
- For an unfamiliar term, ambiguous icon, unexplained total, unavailable action, charge, deadline, permission, or irreversible effect, show the answer near the decision. Do not guess a formula, entitlement, or reason for denial.
- Keep essential instructions outside tooltips and hover-only surfaces. A contextual help pattern must have an independently named trigger, an associated explanation, focus and hover behavior where relevant, pointer access to the content, Escape dismissal where relevant, edge and zoom checks, and a tap or keyboard path. A native title alone is not sufficient.
- Check the ordinary path plus empty, loading, partial, error, unavailable, permission, interruption, and success states when they are plausible for the selected task. Preserve the user's query, work, filters, and return position when recovery needs them.
- Separate a row link from its menu, keep actions discoverable without hover, avoid stacked dialogs that hide the decision, and make disabled controls explain the known reason with a safe next step when disabling is necessary.
- Inspect long labels, enlarged text, narrow layouts, focus visibility, contrast, touch targets, keyboard order, clipping, and return from overlays at the design level. Mark runtime semantics, reflow, screen-reader announcements, actual zoom, and input behavior as unverified unless tested outside Figma.
- For a polished AI-built page, verify the primary control's consequence before recommending cosmetic reduction. A prominent search, booking, submit, or reserve control must have a named outcome and plausible invalid, loading, empty, unavailable, error, and recovery states. Treat a visible control with no observed consequence as a task-path issue, not as a reason to add another decorative section.

### Select controls

Use one real chevron from the selected icon library inside the trigger. Never draw it with a text V. Check for a second native indicator. Center the chevron vertically, inset it from the trailing edge and reserve its width plus spacing so the longest translated value cannot overlap it. Keep a visible label and associate it with the control.

In Design, inspect the applicable default, hover, focused, open, selected, disabled and error variants. In a runnable Make preview, also test Tab focus, opening by keyboard, arrow navigation, selection with Enter, dismissal with Escape and focus return. Check the selected value, narrow widths and enlarged text. Report keyboard behavior as unverified when only static variants are available.

## Poster and graphic composition review

Read the work at its intended encounter: passerby, phone preview, social crop, presentation, or close comparison. Test the actual title, image crop, hardest required credit, and smallest required mark.

- Establish a clear first read, then a useful next detail. If title, image, date, place, price, registration route, or credit is known, keep the retrieval path clear. Leave unconfirmed event facts out of release copy or flag them for the handoff.
- Distinguish an event name from a theme or slogan. A decorative seal, badge, partner lockup, or label must not imply an endorsement or hierarchy that the brief does not support.
- Cover the image, then cover the words. The image should establish a place, action, mood, or central idea; the text should add information the image cannot. Preserve texture, irregular lettering, expressive collision, eccentric margins, and deliberate density when they carry the concept and critical information survives.
- Check the smallest mark, credit, code, date, location, and protected area at output size, realistic thumbnail, and relevant crop. Distinguish an on-screen reduction from a physical proof. A successful code decode from a file does not prove scanning distance in a venue.
- For a series, test every selected piece alone. Repeat an anchor only when it helps the series; do not add a second strip, frame, sticker, or index just because the first one exists.

## Compare typography with evidence

When typography choices are open, inspect actual specimens using available font tools or supplied references. Compare candidates on the actual title and body at intended sizes, including accents and coverage. Record source links and verify licensing. If evidence or access is missing, mark the recommendation provisional and ask for examples or preferences. Never imply a comparison was performed without inspecting it.

## Observable motion review

When motion explains displacement, reordering, transformation or progress, preserve an identifiable anchor that makes the relation between states, origin and destination followable at normal speed, including the return when reversible. For progress, keep a stable reference and make advancement understandable. Preserve intentional expressive breaks outside that explanatory purpose. Do not add ornament for continuity. Watch at normal speed and distinguish observed playback from a prediction.


Use motion checks only when the selected file exposes a prototype transition, keyframe timeline, animated component, or rendered sequence. A still frame can establish hierarchy, not pacing.

- Watch once at normal speed before scrubbing. State what the viewer should understand at each cut, entrance, hold, and handoff.
- Map the incoming cue, attention point, usable reading hold, and transition out. Keep a recurring wipe, cut, or refrain only when it maintains spatial continuity or establishes a deliberate idea.
- Let a gesture finish. Try holding one layer steady when background, headline, and date move together. Remove automatic zooms, bounces, word cascades, and constant drift when they compete with the message.
- For simultaneous elements, subtract the latest first fully readable frame from the earliest obstruction frame, then divide once by the frame rate. If the obstruction is at or before the latest arrival, common exposure is zero. This interval cannot exceed any individual exposure. Verify actual readability with playback.
- Measure the actual exposure of the complete invitation, not only the total shot length. Record the first frame where the full message is visible, the first frame where it is obscured or leaves reach, and interruptions between them. Use the file's actual constant frame rate or presentation timestamps when available.
- Check the longest continuous reading opportunity, final hold, silent pass, alternate crop, reduced-motion intention, and loop boundary when relevant. Report a timeline estimate, rendered playback, and viewer test as different evidence types.
- Do not claim readability, accessibility, or comprehension from frame counts alone.

## Make a targeted correction

On the authorized copy, resolve section necessity first. For confirmed issues in the remaining content, use the following options:

1. Reassign attention by changing position, measure, weight, contrast, crop, spacing, or grouping.
2. Absorb variable content with wrapping, Auto Layout direction, Hug contents, Fill container, flexible dimensions, or a supported min/max envelope.
3. Reorganize the hierarchy, stack, grid, state, or sequence.
4. Close any gaps left by removed decoration.
5. Reveal noncritical supporting detail through a persistent expansion or accessible contextual help pattern.
6. Annotate a runtime, physical, legal, content, or product decision that Figma cannot prove.

Do not use smaller text, compressed spacing, hidden data, a shorter fabricated label, a decorative badge, or an extra generic card as the first correction. Preserve the same intent and facts. Keep proposed alternatives beside the unmodified reference copy and label them with scope, condition, and evidence.

After each change:

1. Reapply the exact failing content, crop, state, or motion interval.
2. Recheck the original content and one neighboring use.
3. Check the opposite support when relevant, such as wide versus narrow, pointer versus keyboard, still versus motion, or individual poster versus series.
4. Confirm that hierarchy, meaning, actions, bindings, components, variables, styles, instances, and working paths remain intact.
5. Keep unresolved cases visible and labeled. Do not convert a proposal into a fact.

## Recheck typography and iconography before delivery

Inspect the final title, body, accented characters and representative symbols at actual desktop and mobile sizes. Check wrapping, missing glyphs and clipping. Confirm that common icons come from the chosen set and remain recognizable, optically consistent and aligned with adjacent text across states. Check stroke weight and any custom exceptions. Confirm approved choices survived revisions. Report unresolved rendering, coverage or licensing questions as provisional.

Before delivery, check that library instances remain attached in Design and that Make controls retain their library behavior. Recheck select indicators and keyboard results where applicable. Verify that each redesigned section still supports its original decision and that removed sections left no unique information behind. Check that omitted journeys and decorative left rules have not returned in narrow variants. Compare title styles across text ranges. Verify that warnings and demo labels still match each destination in scope. In Audit, report issues without editing.

Before delivery, inspect the rendered result at the same dimensions and state as the reference when available, including the whole composition and changed repeated elements. Check a relevant narrow or alternate view and changed controls when accessible. If an equivalent view or interaction cannot be inspected, state that limitation instead of claiming a successful comparison.

## Evidence and reporting

Use these labels:

- **Observed**: visible in the selected Figma artifact.
- **Prototype-verified**: the stated Figma interaction was exercised and produced the observed result.
- **Export-checked**: the stated export or render was inspected at a named size or format.
- **Proposed**: a correction or behavior prepared but not verified.
- **Requires runtime or physical test**: semantics, keyboard behavior, screen-reader output, reflow, device behavior, comprehension, scanning distance, print proof, or other behavior Figma cannot establish.

Report a compact table or note with: scope, mode, moment of use, preserved quality, finding or passed condition, exact location, trigger, consequence, evidence label, smallest correction, before/after result, false positive or valuable exception, and remaining validation. Mention when the audit was static only. Never claim that the whole product, campaign, file, or system is free of slop from a partial selection.

Keep source records and private before/after notes outside the artwork when possible. Do not include private data, credentials, client material, or internal paths in a reusable skill, shared Figma frame, or marketplace package.

## Completion standard

Finish only when the authorized scope has been inspected, the essential reading or task path is stated, the source remains preserved, every material finding is localized and evidence-labeled, corrections were rechecked on copies, and remaining runtime, export, physical, content, legal, or viewer tests are explicit. If no material issue is found, say which conditions passed and which conditions were not assessable.
