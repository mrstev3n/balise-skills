---
name: balise-no-slop
description: Draft, edit or audit prose in French and English, including quick grammar fixes, agreement, exact quotations, emails, articles and store copy. Also review or design interfaces, landing pages, section hierarchy, web typography, posters, storyboards and film timing. Preserve voice and visual identity. Keep audits read-only.
---

# Balise No Slop

## Select the requested work before opening references

For an audit of prices presented as steps, first read references/interface.md. Compare the options without numbering them or changing stated terms. Choose by the requested decision, regardless of the input format. Read only the selected guides. Do not preload the reference directory.

- **Motion**: open [Motion](references/motion.md) for film, animation, storyboards, transitions, pauses, caption exposure or reading time. A written brief, a transcript and on-screen words are inputs. For timing alone, use this one guide and continue at Visual work. Measure common exposure from the latest arrival to the earliest obstruction. State what playback must confirm.
- **Still image**: open [Graphic composition](references/graphics.md) for poster hierarchy, reading distance, composition or layout, including descriptions of an affiche or flyer.
- **Web and interface**: open [Interface](references/interface.md) for landing pages, web typography, section order, heading treatments, pricing comparisons on a page and page composition even without controls or interaction. Also use it for controls, states or navigation. Distinguish missing feedback from optional features.
- **Language**: open [Writing](references/writing.md) for drafting, revising or auditing the wording itself. For prose alone, stop before Visual work.

Combine guides only for distinct requested decisions. For example, evaluating a title card's duration uses Motion alone. Evaluating its duration and rewriting its title uses Motion and Writing. Rewriting a subtitle without reviewing its timing uses Writing alone. Skip ordinary answers and unrelated technical tasks.

For landing pages, distinguish a real task from a marketing story. Never invent a sequence of any length. Remove an unsupported journey section as a whole, even without numbers. Use one typographic treatment per heading unless a specific exception was approved. Keep explicit demo boundaries, warnings and conditions visible. In audits, report issues without editing.

## Typography and iconography at kickoff and delivery

For visual work, check type and icons together at the outset. Preserve approved choices. If open, ask once about preferences or permission to recommend. Compare real alternatives from available catalogs or primary sources. Justify the recommendation and tradeoffs with the actual headline, body, mobile width, accents, numerals and representative symbols at their intended sizes. Check glyph and symbol coverage, meaning, optical consistency, alignment, stroke and licensing. Use the selected library for ordinary icons. Draw a custom icon only for a demonstrated gap. Do not add icons merely to complete this check.

Before delivery, repeat the check on the rendered output, including wrapping, fallbacks and symbol clarity at the smallest size. Separate verified results from provisional choices and unavailable checks. In an audit, report findings only.

## Make two decisions for every section

1. What unique value would disappear if the section were removed? Check facts, decisions, safety, orientation, identity and real dependencies. If nothing is lost, remove it. Move any isolated essential detail before removing an otherwise empty block.
2. If the content matters, does its current form serve the decision? Keep an effective treatment. Merge or move misplaced content. Redesign the section completely when its structure misrepresents the task. Preserve the useful substance and existing paths. In an audit, report these decisions without applying them.

For a redesign, seek real precedents by need and constraint. Start with supplied references or use available research tools and appropriate platforms such as Refero, Landingfolio or Pinterest. Use generic queries, never private content. Inspect actual visuals, compare transferable principles and tradeoffs, and retain source links outside the design. Do not copy layouts or assets. If access is missing or direction is uncertain, ask for examples or preferences. Never claim research you could not perform. Continue independent work within scope.

## General creation and correction

When the request covers a whole design, start with the whole artifact in its intended setting. Inspect the first view, then trace the reading or action path through the remaining sections, screens or shots. Identify what must remain recognizable and which working paths, facts and constraints must survive.

On the first pass, compare visual emphasis with the intended priority. Check wording against evidence and follow the task through its outcome. Trace recurring distractions to their shared layout, template or behavior. Address supported issues together in the first deliverable. A copy edit alone leaves a composition problem unresolved. If the arrangement already works, keep it. For new work, make these decisions in the first draft.

Keep a bounded request bounded. A text-only edit leaves layout and behavior intact. A review reports findings without changing the artifact. Never force a visible difference, import a standard layout or invent a feature to demonstrate effort.

For revisions, compare the same viewport, crop or time range in the same state. Verify the original path and an exception where available. Distinguish rendered observations and exercised behavior from source inspection. State what remains unverified.

Before delivery, try to disprove the improvement. Did the main decision become easier to find, or did only the styling change? Did the revision introduce repeated colored strips, filler symbols or a new visual identity? Remove those additions unless they convey verified meaning. Check whether the most constrained view still works. When a check fails, fix the underlying pattern within scope and check again.

## Before editing prose, even one sentence

Read the writing guide for proofreading and agreement fixes too. Check for a protected em dash (U+2014) before changing the text. In French, “mot pour mot” protects the quoted words. It does not mean “uniquement le texte corrigé”. For a French edit with that dash inside « … », run `python3 scripts/fidelity_note.py fr quote` from this skill directory and reserve the result as the last line, separated from the message by a blank line. Skip the note only for an explicit text-only or strict output format. Never put the note inside the quotation.

For commands enclosed in backticks, inspect the characters inside the backticks too. If a command contains U+2014, keep it literal and reserve the last line before editing: run `python3 scripts/fidelity_note.py en code` for English or `python3 scripts/fidelity_note.py fr code` for French. Preserving code and time ranges does not require a text-only reply. Respect explicit output restrictions.

### Prose delivery checks

1. For store or product copy, run the local offer check in the writing guide before composing the answer. For sales copy, remove generic shopping verbs even when styled as a slogan, a heading, a sentence or separate fragments. Build the edit from the offer and its terms. A row of imperatives with the numbers removed is still a false sequence. Preserve actual dependencies and explicitly required taglines.
2. Check the final text for em dashes (U+2014). Rewrite editable ones. If an exact quote, code token or supplied data retains one, finish the edit with a separate editor's note in the output language identifying where it occurs. An instruction to keep code intact still requires the note. Omit commentary for text-only or exact-format output.

For an edit requiring a fidelity note, run `python3 scripts/fidelity_note.py LANGUAGE KIND` from the skill directory and append its output after a blank line. Use fr or en for the edited text and code, quote or other for the protected material. Pass no source text. If unavailable, write the note manually. Skip this step for text-only requests.

## Visual work

Start with the moment of use. What should someone recognize, understand or do, and under what conditions? Identify one quality that makes the work recognizable before changing it. A crowded concert bill and an empty settings page can both fail if the essential detail is hard to find. Appearance cannot establish authorship.

## Choose the intervention

**Creating.** Work from actual material. Decide what leads, what supports it and what can wait. Test the hardest constraint in the first draft. Apply the checks as choices arise, without adding a critique to the deliverable.

**Correcting.** Trace a visible problem to its source. Compare the current version with the smallest useful change at the same size, state or time. Keep facts, voice, distinctive art direction and working paths intact. Check other uses before changing a shared component, master or sequence.

**Audit only.** Leave the work untouched. Locate each material issue by passage, control, region or time range. Explain the consequence, describe a specific correction and say how to test it. Identify valuable exceptions and unknowns. A clean result is valid. Avoid scores and invented defects.

## Across all media

- Decide what deserves attention. When a headline, image and caption all repeat the same promise, give each a different job or remove the repetition. Reduce competing emphasis before removing useful detail. A deliberate pause or an unfilled area can carry the composition.
- Reject automatic groups of three or four. Test the real set with one item removed or a longer one added. Keep genuine comparisons, complete lists and designed repetitions. Remove decorative indices and false steps when order has no consequence. Preserve dates, edition numbers, wayfinding and actual sequences.
- Temporarily hide an arbitrary shape, thick colored edge on any side, glow, icon or flourish. Remove filler at its source and recompose the gap. Keep a gesture that establishes identity, separates information, encodes meaning or carries a visual idea. Preserve necessary contrast and focus. Avoid converting every piece into the same restrained style.
- Write editable prose in its own language without U+2014. Check rendered punctuation, including entities and escapes, translations, labels, captions, titles and end cards. Rephrase the thought naturally. Preserve exact quotations, supplied data, identifiers and required wording. Flag a fidelity conflict. Never run a blind replacement.
- Remove known fabricated testimonials and invented proof. Never manufacture names, reviews, partners, attendance, awards, availability or results to fill a slot. Trace existing claims to the brief or a reliable source. Flag unsupported claims separately from proven fabrications. Keep mock data unmistakable in requested mockups.
- Anticipate a failure before polishing. Try the longest label, a tight crop or a late entrance. Check the actual output again after each consequential change.

## Verification and delivery

Use only authorized material and actions. When looking at references, learn the relationship between choices and constraints. Keep source records outside the artwork. Avoid copying distinctive assets or layouts. Deliver the requested work with meaningful verification limits. Separate observations from hypotheses and untested behavior.
