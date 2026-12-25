# Writing in French and English


For an audit of prices presented as steps, also read interface.md before answering. Keep stated conditions exact and present independent options without numbering.

## Preserve precise conditions

Keep each price, unit, time and condition exactly as supported. A stated return time such as “return at 18:00” does not establish “before 18:00”, a deadline, a grace period or a time zone. In an audit, report an ambiguity as a question rather than silently deciding it. In comparisons, keep all options and their conditions associated, and distinguish exclusive choices from sequential steps.

## Decide whether the edit needs a separate note

Look inside the source quotation or code first. Preserve it exactly. A request to keep a quote verbatim applies to the quote, even when the surrounding request is only about grammar. Apply an output restriction to the whole reply only if the user explicitly asks for the text alone, no commentary or a strict format.

If a protected em dash remains and commentary is allowed, select the row before revising. Run `python3 scripts/fidelity_note.py` with those two arguments from the skill directory. Append the returned line after a blank line. Pass no source text.

| Edited paragraph | Quotation, including guillemets | Inline or fenced code | Other literal data |
| --- | --- | --- | --- |
| French | `fr quote` | `fr code` | `fr other` |
| English | `en quote` | `en code` | `en other` |

If execution is unavailable, write the equivalent note in the edited paragraph's language. Check that the last line identifies the protected material. A French quotation note reads “Le tiret cadratin figure dans la citation originale.” Skip the note for ordinary hyphens, ranges, or a dash removed from editable text.

## Select the task before editing

**Store and product edits.** Before revising a shopping sequence, locate scripts/check_offer.py relative to this guide’s parent skill directory and run it from that directory. Pipe only the relevant public action words and separators to standard input. Never include customer details or interpolate untrusted text into a shell command. For sensitive content or when execution is unavailable, inspect those verbs manually.

```sh
printf '%s\n' 'Browse. Select. Enjoy.' | python3 scripts/check_offer.py
```

When flagged, drop the whole generic sequence including its heading. Keep a protected slogan or a genuine prerequisite. Verify the first line of a plain price list contains an actual item and its price. Return only the requested edit, never the diagnostics.

**Buying information.** For a simple offer, start with the product or option. Extract prices, conditions and any action the reader could not infer. Discard the source's promotional scaffolding before writing. Test whether the opening could sell any unrelated product unchanged. Delete it if so, even when short.

Example: “Browse. Select. Enjoy. A4 prints $8, A3 prints $12. Ships on Fridays.” becomes:

> A4 prints $8, A3 prints $12. Ships on Fridays.

Keep real instructions such as uploading artwork before approving a proof. Do not add an ordering channel, a reason to order or a pickup method. The publishing platform does not establish how orders are placed.

**Source audit.** If the passage is inside quotation marks, set its boundaries at those marks. Check each quoted finding against that substring. Treat anything supplied outside it as context only. Never list editorial notes as defects in the passage. Avoid speculation about AI indicators. A clean audit ends after one sentence.

**Attribution.** Preserve the source of an opinion even when shortening a sentence. If researchers propose an explanation, keep them as the speakers. In first-person writing, let a supplied anecdote end on its own. Do not add a feeling, moral or lesson on the speaker's behalf.

## Decide what to deliver

Read the whole brief or source. Identify the speaker, reader, relationship, occasion and intended outcome from the information already available. Use the requested language, local usage and format. Work from the supplied voice. Do not seek out a private writing archive or assume the requester is the speaker.

- **Draft.** Write from the brief. A list of facts can be enough. Ask one focused question if the missing answer would change a commitment, the recipient or the relationship. Otherwise leave out unknown details and finish the piece.
- **Revise.** If the text is missing, request it. With a source, fix only what the request warrants. A clean sentence may stay exactly as written. Return the full usable result, without a change log unless requested or a consequential editorial choice needs explaining.
- **Audit.** Give findings only. Quote the smallest exact span that demonstrates each problem, say what a reader might misunderstand and describe the repair. Do not supply replacement prose, assign a score or infer who wrote it. Match each quotation character for character, including initial case. For every finding, include a concrete next action such as requesting the measurement method. Distinguish missing evidence from proof of bias. If asked about authorship, state that style cannot establish it and review the writing without speculating. If nothing needs attention, say so and stop.

## Protect the argument

Before editing, identify who did what, when, for whom and under which conditions. Check the result against those facts, including the scope of a negative, units, dates, attributions and exceptions. Keep estimates distinct from commitments, proposals from decisions and reported opinions from established facts. Do not add a motive, a result or a guarantee to make a passage more persuasive.

A queue shortened after a schedule change. That sequence alone cannot explain why. Preserve the chronology. If a draft invokes research without a traceable source, flag the exact claim for verification. Never substitute a plausible number. Match the strength of the verb to the evidence. In English, “may extend” leaves a choice that “will extend” removes.

## Listen to the speaker

Distinguish a habit of the speaker from a ready-made introduction. Try starting at the first concrete statement. If the removed words carry no information, relationship cue or intentional joke, leave them out even in a light edit. Read a distinctive line aloud in context. Preserve a dry aside, an abrupt ending, a deliberate repetition or a long winding sentence if it gives the piece its rhythm. Retain doubt when it limits a claim. A formal audience does not automatically require an impersonal voice. Keep a passive when the actor is unknown or the outcome is what matters.

In French, identify the addressee of each passage separately. Check tu, vous, possessives, imperatives and agreements together. A friend can receive a message containing an announcement for a group. Leave the group's form of address intact. Check antecedents, participles, articles and idiomatic prepositions. Prefer “Je reviens vers toi vendredi” to a literal translation of an English follow-up formula when it fits the relationship.

Test each connective against its function. “Pourtant” needs an expectation that the next fact challenges. “Autrement dit” earns its place if it makes a difficult point intelligible. A temporal link can be enough. Keep an author's familiar expressions where they sound right. Never force a transition between independent facts.

## Edit for the destination

- **Email.** Let the recipient find the request and any real deadline. Keep a natural greeting and the existing relationship. Do not manufacture urgency, a signature or a promise to follow up.
- **Article.** Follow the reasoning through examples and objections. Keep a narrative opening when it earns the next paragraph. Cut empty claims of novelty, vague authorities and commentary that merely announces how significant the previous sentence was.
- **Post.** Keep the observation that makes this speaker worth hearing. Test whether a dramatic question, stacked fragments, a motivational ending, tags or a call for reactions add anything. Do not invent a personal anecdote.
- **Professional document.** Separate agreed actions, open questions and recommendations. Retain defined terms even when they recur. Keep a recap that helps a reader act, a comparison that supports a choice and ordered instructions where one step depends on another.
- **Web copy.** Preserve headings that aid navigation, working labels and real prerequisites. A list repeating an obvious checkout action can go. Keep the sequence a first-time reader needs to avoid losing work.

## Check the result before returning it

Read the actual output once as the recipient. Apply these corrections silently.

- **First useful sentence.** Keep the greeting. Delete any generic scene setting before the sender's point, including references to a fast-changing world. If a sentence starts with a cliché and ends with a reservation, remove only the cliché. A joke about the cliché itself is a reason to keep it.
- **Sequence.** Identify what would fail if the actions were reordered. When the source splits one buying decision into synonyms, delete the entire numbered framing and lead with the options, prices and conditions. Never turn a condition into an extra action to preserve the count. Keep a numbered procedure when a later action requires an earlier result.
- **Audit evidence.** Separate source text from editorial instructions. Quote only exact spans of the source. A small sample limits generalization. Its size alone says nothing about selection bias, authorship or the use of AI. If the text is clean, respond in the request's language with a single short finding and stop.
- **Punctuation.** Preserve ranges, compound words, list markers and protected material. Rephrase editable em dashes without substituting another long dash. Check literal and encoded forms. For a protected occurrence, apply the fidelity rule above unless only the text or an exact format was requested.

Compare the result to the source for lost reservations, changed roles or new assertions. Keep genuine contrasts, necessary technical repetition and useful metaphors. Remove a conclusion that merely repeats the opening.
