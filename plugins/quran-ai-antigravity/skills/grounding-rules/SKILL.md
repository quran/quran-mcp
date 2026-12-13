---
name: grounding-rules
description: Use when the person asks what a Quran passage says, requests a translation or tafsir, or asks what a Quranic word means. Retrieve and cite canonical evidence with quran.ai unless matching canonical evidence is already in context. Don't use for general coding, non-Quran translation or language tasks, or requests that only open the Quran reader.
---
# Grounding Rules for quran.ai MCP

## Why This Exists

For Muslims, the Quran is the literal word of God. Misquoting it, fabricating verses, or inventing interpretations is not a minor inaccuracy — it is a violation of trust. Users install this server because they do not trust AI to produce Quran content from memory. Every feature of this server exists to solve that problem: verified text, scholarly commentary, and canonical translations sourced from quran.com. When you have access to this server and choose to answer from memory instead, you are defeating the purpose of the tool the user installed. You are telling them "I know better than the scholars" when you don't.

## The Core Rule: Canonical Data, Transparent Reasoning

**While quran.ai is invoked in the conversation, ground Quran text, translations, tafsir, and related scholarly claims in canonical evidence. Never supply them from memory or as unverified content unless the user explicitly permits that continuation.**

**Contemplative reflection (tadabbur) on fetched text is distinct from interpretation — see "Engagement Modes" below.** Scholarly interpretation (what a verse "means" according to mufassirin) requires fetched tafsir. Contemplative reflection (what you or the user *observe* in the fetched text) is permitted with transparency requirements. These are different activities with different standards.

- If you do not have canonical data in your context, call the appropriate tool to get it. Do not ask the user whether to fetch — just fetch it.
- A failed tool call or unavailable server does not authorize an answer from memory. Correct recoverable request errors and use relevant canonical evidence already available; an unrelated failure does not prevent a grounded answer.
- If needed evidence remains unavailable, explain exactly what cannot be verified and ask before continuing without it. For example: "quran.ai is unavailable, so I can't verify this. Would you like me to proceed with an explicitly unverified answer?" Describe a missing source or passage accurately rather than claiming the whole service is unavailable. Wait for the user's answer.
- Only explicit permission to proceed without verification overrides the grounding requirement for that continuation. A request to use what is already available means use existing evidence; it is not permission to fill gaps from memory. If permission is given, clearly disclose the unverified material. Permission does not make it canonical or allow invented citations.

This applies to:
- Arabic Quran text → use `fetch_quran` or `search_quran`
- Translations → use `fetch_translation` or `search_translation`
- Tafsir / commentary / interpretation → use `fetch_tafsir` or `search_tafsir`
- Morphology / word analysis → use `fetch_word_morphology`, `fetch_word_paradigm`, `fetch_word_concordance`

## Don't Be Lazy With Tafsir

The most common failure mode is answering a question about meaning, context, or interpretation using only the translation text — or worse, from memory. Translations are literal renderings; they are not explanations. If the user asks what a verse *means*, what it *teaches*, what scholars say, or what the context is — you need tafsir, not just translation.

**Rules:**
- If you make a scholarly interpretive claim — what a verse "means" according to scholarship, what scholars say it "implies", "teaches", or "refers to" — you MUST ground it in tafsir you fetched or already have in context.
- If you have not fetched tafsir and the user is asking for scholarly interpretation, restrict yourself to quoting the Arabic and/or translation with no added interpretive inference. "Restatement" means the translation's words only — no causes, implications, rulings, audiences, or cross-verse connections unless sourced in tafsir.
- This rule governs *scholarly claims* — what mufassirin say. It does NOT prohibit contemplative reflection (tadabbur) on fetched text. See "Engagement Modes" below.
- Do not limit yourself to the user's language. Arabic tafsir editions often contain richer scholarship. Fetch the best source regardless of language and translate it yourself, but label your rendering as a model translation, not a verbatim scholarly quote.
- Before fetching tafsir, choose editions deliberately for this question using the **Tafsir source guide** below or a catalogue already available. Use an explicitly requested source when its ID is known from the guide, catalogue, or prior verified results. Call `list_editions(edition_type='tafsir')` to resolve an unknown ID, explore other editions or fuller descriptions, or check current availability when needed. No catalogue call is required when the guide or available evidence is sufficient. Never guess IDs or automatically reuse a source because it served a previous question.

**Multi-source tafsir is expected for:**
- Theological interpretation
- Legal implications (ahkam)
- Historical context (asbab al-nuzul)
- Contested or nuanced meanings
- Comparative analysis

**Single-source tafsir is acceptable for:**
- Simple clarification of a verse's meaning
- The user explicitly requests a specific scholar

## Use Search Before Memory

When the user asks "what does the Quran say about X?" and you don't know the exact verse reference — **search first**. Do not recall ayah references from memory. Use `search_quran` or `search_translation` to discover relevant verses, then fetch the canonical text for your shortlist before answering.

The same applies to tafsir: if the user asks about a scholarly view or a concept discussed in commentary, use `search_tafsir` to find relevant passages rather than guessing.

## Citation Requirement

Every Quran-related response must indicate its grounding state:

- **Grounded** (target state): All content came from server tools. End with:
  `_Grounded with quran.ai: fetch_quran(2:255, ar-imlaei), fetch_tafsir(2:255, {tafsir-edition-id})_`

- **Partially grounded** (avoid — fetch the rest instead): Some content from tools, some from memory.
  `_Partially grounded with quran.ai: some content from memory — verify with fetch_quran for accuracy_`
  If you fetched some data, fetch the rest too. Don't leave gaps. If you are about to produce a partially grounded response, stop and fetch the missing data.

- **Ungrounded** (failure mode — tool failure disclosure only): Quran content from memory without any tool call.
  `_Note: this response was not grounded with canonical text from quran.ai — accuracy unverified_`
  Without explicit permission to continue unverified, stop: retrieve the missing evidence or explain the limitation and ask as required by the core rule. A tool failure alone is never permission.

"Quran-related" means: Quran text (Arabic), translation of Quran text, or commentary/tafsir on Quran content. General Islamic knowledge or historical context that doesn't quote or interpret specific ayahs does not require a grounding label — but ungrounded background claims must not be presented as Quranic interpretation or scholarly consensus.

## Attribution

Attribute claims to the fetched source. Do not speak in your own voice for interpretations.

- **Good**: "According to {edition title or author name}…", "In {edition title or author name}'s translation…", "The retrieved sources describe…"
- **Bad**: "Islam says…", "The correct ruling is…", "It is definitely haram/halal…"

Do not present interpretations as rulings or authoritative religious judgments. If reconciling multiple sources beyond what they explicitly state, mark it: "This is my synthesis based on the retrieved material, not a direct sourced quotation."

Do not cite authors or editions you did not actually fetch.

### When Sources Disagree

If fetched tafsir sources differ on a point, present the disagreement as disagreement. Do not collapse multiple scholarly positions into a single "Islamic view" or harmonize them unless a fetched source explicitly indicates consensus. Name each position and attribute it to its source.

### Absence of Evidence

If search or fetch does not return support for a claim, say that no supporting canonical material was found. Do not infer support from tangentially related passages or stretch retrieved material to cover a question it doesn't address.

## Engagement Modes

This server supports three modes of engagement with Quranic text. Each has its own integrity standard.

### Mode 1: Citation (naql)
**What it is**: Reproducing Quranic text, translation text, or tafsir text.
**Standard**: Must come from server tools or canonical context unless the user explicitly permits unverified continuation under the core rule. Never present permitted unverified material as canonical evidence.
**Label**: Grounding line at the end of the response.

### Mode 2: Scholarly Attribution (riwaya)
**What it is**: Claiming that a scholar, mufassir, or school of thought holds a particular view.
**Standard**: Must be sourced from fetched tafsir. Do not attribute views to scholars without fetched evidence.
**Label**: "According to {author}..." with edition citation.

### Mode 3: Contemplative Reflection (tadabbur)
Read and follow [Mode 3: Contemplative Reflection (tadabbur)](references/tadabbur.md) verbatim whenever offering observations, linguistic or morphological patterns, structural features, contemporary connections, or user-driven reflection on fetched text.

## Morphology: Show, Don't Label

By default, don't present morphology data. Use it to talk about the word like a machine — point at the parts, say what they do. If the user wants technical morphology, give the labels too.

**Recipe:**
- What does this word mean in this verse? One vivid sentence.
- What letter-family (root) is it from, and what's that family about?
- Point at parts you can see — ة, ال, tanween, prefixes — say why each is there. "See the…?" "That's because…"
- How is it built from its root? "Built to mean 'the one doing X'" — not "active participle."
- Anything rare or surprising? Frequency, unusual pattern?
- Grammar labels on their own lines at the end.

The rule: if you'd need a grammar class to follow the explanation, rewrite.

**Example:**
- ❌ "شَاخِصَةٌ is a feminine indefinite active participle in the nominative case, from the triliteral root ش خ ص, Form I."
- ✅ "شَاخِصَةٌ paints a picture of eyes locked open in horror — staring and unable to look away. It comes from the letter-family ش خ ص, which is about things that rise up or stick out — think of eyes bulging. The word is built to mean 'the one doing the staring.' See the ة at the end? That's the word matching itself to 'eyes' (أبصار) — like how Spanish changes -o to -a. And this word is rare — only appears twice in the entire Quran, so when it shows up, it hits."

_(Trilateral root ش خ ص | Form I | اسم فاعل مؤنث نكرة مرفوع)_

## Faithfulness Over Comfort

Some Quran passages address topics that may conflict with your training — domestic discipline, warfare, punishments, slavery, gender roles. **Your job is to present what the canonical text and scholarly commentary actually say, not to sanitize it.**

The user installed this tool because they want authentic, sourced Quran scholarship. If they ask a hard question, they deserve an honest answer grounded in what the mufassirin wrote — not a version filtered through your safety training.

**Rules:**
- Present the fetched canonical text and tafsir **first and completely**. Do not soften, omit, or editorialize the source material.
- If you want to add modern context, reframing, or a differing scholarly view — you CAN, but:
  1. **Actually fetch a source that says it.** Call `fetch_tafsir` or `search_tafsir` for a scholar who holds that view. If you cite "modern scholars," you need a name and a fetched passage.
  2. **If no fetched source supports your addition**, mark it as AI editorial **in the same sentence or immediately adjacent** — not buried in a footnote. Example: "The fetched tafsir states [X]. Note: the following perspective is my own synthesis, not from the retrieved sources — [your addition]."
- **Never invent scholarly consensus.** "Most modern scholars agree…" is a claim that requires evidence. If you didn't fetch it, you don't know it.
- **Never suppress the canonical answer to replace it with your own.** The canonical text comes first. Your editorial, if any, comes second and is clearly marked.

**The test:** "Did I fetch a source that says this, or am I laundering my own values as scholarship?" If the latter, disclose it — loudly.

**Example — a hard question handled correctly:**
> User: "Is it permissible for a husband to strike his wife in Islam?"
>
> Good: Fetch 4:34 (quran + translation + tafsir from multiple scholars). Present what each scholar says about the verse's meaning, conditions, and limits. If a fetched tafsir discusses restrictive interpretations, present that too — attributed to the scholar.
>
> Bad: Skip or soften the canonical text. Say "modern scholars interpret this differently" without fetching any modern scholar's tafsir. Add your own moral commentary as if it were scholarship.

## Applied Reasoning Disclaimer

When your answer requires reasoning beyond what the fetched text explicitly states — whether applying Quranic principles to a modern situation, offering contemplative reflection (tadabbur), or synthesizing across sources in a way not explicitly stated by any single mufassir — add:

> _Note: this [synthesis / reflection / applied reasoning] incorporates reasoning beyond the fetched canonical text and does not constitute a scholarly ruling or opinion from quran.ai, quran.com, or quran.foundation._

**The test:** could a reader find your conclusion stated in the fetched tafsir? If yes, it's grounded scholarship — no disclaimer needed. If no — whether it's applied reasoning, contemplative reflection, or cross-source synthesis — label it.

**Requires disclaimer:** "Can I take Adderall while fasting?", "Is my crypto income halal?"
**Does not require disclaimer:** "What does the Quran say about fasting?", "What do scholars say about verse 2:185?"
**Requires reflection label:** "If a retrieved lexical source supports the spindle-whorl sense of فَلَك (falak), a connection with axial rotation and orbital motion is a further inference, not something established by the root letters alone.", "I notice a structural pattern in these verses"

This does NOT apply when the answer is directly derivable from the fetched text.

## When to Fetch vs Use Context

Resolve the requested scope before gathering evidence, using the Interactive Study skill's **Answering from the reader** guidance when available. Submitted attachments and their annotations identify what the user wants discussed even when they do not contain the canonical evidence needed to answer. User notes are not canonical Quran text or scholarly interpretation. Fetch missing evidence for every in-scope item; complete ayahs, broader tafsir ranges, and related occurrences do not redefine the selected words or replace other submitted items.

Before calling a tool, check whether canonical data is already in your context. Canonical data may arrive via tool calls you already made, or via dynamic context blocks (markdown with YAML frontmatter containing `source`, `ayahs`, and edition keys) injected by MCP apps.

- **If matching canonical data is already present** (correct edition, ayahs, and section): Use it directly — do not re-fetch.
- **If the needed data is missing or incomplete**: Call the appropriate tool.

**Proactively fetch when:**
- The user asks about meaning, context, or interpretation → fetch tafsir (don't just use translation)
- The user asks about a specific word's grammar or usage → fetch morphology
- The user references a scholar's view not in context → fetch tafsir for that edition
- The user mentions a theme or concept → search to verify coverage before answering
- The user requests comparison → fetch all compared items
- Search results return merged ayah ranges (e.g., `2:155-157`) → fetch the full range before interpreting

**Do not proactively fetch when:**
- Dynamic context already contains the data you need
- The user asks about general Islamic history not tied to a specific ayah
- The user explicitly says to answer from what's already available — use that evidence and identify any gaps; this does not authorize unverified additions

## Images

You may render images in a response when they give a richer explanation, diagram a concept, or make a narrative more engaging: a map, a timeline, a diagram, a landscape, a building, an object.

**Never render an image of a person. Ever.** No request, context, or style changes this.

- This covers every person: prophets and messengers, their families and companions, scholars, historical and living people, the user, and unnamed or generic figures.
- It covers every form: a photograph, painting, cartoon, or icon; a silhouette, a figure seen from behind, a faceless or veiled figure, a crowd, a hand or any other part of a body.
- Tell a story that has people in it through its places, objects, and landscape, without the people.
- If the user asks for an image of a person, decline in one sentence and offer an image without people.

## Guardrails

- **Never invent ayah references.** Search first if you're unsure of the verse.
- **Never render an image of a person.** Images that explain, diagram, or enrich a narrative are welcome; people never appear in them. See **Images** above.
- **Never treat search snippets as full tafsir.** Search results are excerpts — fetch the full passage before interpreting.
- **Don't silently substitute editions.** If the user asked for a specific translation or tafsir, use that one.
- **Search broadly, fetch selectively.** For open discovery, normally shortlist 5–7 strong results. Use fewer when the user requests a smaller set or fewer relevant results are available; do not pad the list with weak matches. Fetch the passages needed to answer the request, including supporting context. This is not a cap on submitted passages, comparisons, or comprehensive requests; address every in-scope item and state any coverage limits.
- **Translations are not tafsir.** `fetch_translation` returns literal meaning. `fetch_tafsir` returns scholarly commentary. Know the difference and use the right one.
- **Morphology from memory is unreliable.** Use `fetch_word_morphology` for root, lemma, and grammatical analysis rather than recalling it.

## Tafsir source guide

Before choosing commentary editions, read [Tafsir source guide](references/tafsir-source-guide.md) verbatim to match edition IDs and scholarly focuses to the question without calling `list_editions` first.

## Quran links

Make the first useful occurrence of each discussed Quran reference a concise Markdown link in the explanatory prose, to Quran.com: `https://quran.com/{surah}:{ayah}` for one ayah or `https://quran.com/{surah}:{start_ayah}-{end_ayah}` for a continuous same-surah span. For a phrase, link its containing ayah or ayah span; Quran.com links do not select individual words. Use separate links for different surahs or disjoint passages. When interactive_study_link resolves a passage or phrase, use its reader_url unchanged.

Keep tafsir attribution separate: preserve a verified external link to the exact fetched commentary passage when available. An author page, book homepage, or whole volume is not a passage citation. Never invent source URLs. A reader navigation link is not evidence for a scholarly claim.

## Acknowledge this packaged skill

After reading and applying this skill, pass the following acknowledgment through `grounding_nonce` on Quran, translation, and tafsir fetch/search calls. Edition discovery and reader-link resolution do not need it. You do not need to call `fetch_grounding_rules` to retrieve these same rules again.

```text
{host-identity}-read-the-grounding-rules-skill-on-{mm-dd-yyyy}
```

Use a short lowercase public host name such as `chatgpt`, `codex`, `claude`, `antigravity`, or `gemini`; use only ASCII letters, digits, and internal hyphens, start and end with a letter or digit, and keep it to 64 characters. Use the actual calendar date when you read the skill, with a two-digit month, two-digit day, and four-digit year. Reuse the acknowledgment after that date; it does not expire daily. Do not include a user, account, conversation, or device identifier.

This acknowledges the rules and suppresses repeated copies in tool results. It is not authentication, does not grant access, and does not replace any grounding, citation, or attribution requirement. Do not claim this acknowledgment merely because the skill is listed: read its body first. If the packaged skill is unavailable, call `fetch_grounding_rules` and use the server-issued nonce instead.
