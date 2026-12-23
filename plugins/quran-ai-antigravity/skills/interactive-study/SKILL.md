---
name: interactive-study
description: Guide substantive Quran study, including personal discovery informed by past conversations, reflective verses, and open inquiry into tawhid and the Quran's claims. Use for grounded questions, embedded passage links, reader navigation, selections, attached passages, voice or chat reader control, and finding, organizing, or synthesizing the user's notes. Don't use for unrelated coding, file, or note-taking tasks outside Quran study, or for a request that only opens the reader (call interactive_study directly).
---

# Interactive Quran study

Use `interactive_study` when the user wants to open the Quran for interactive reading or study. The reader supports ayah, word, and phrase selection.

## Read, select, ask, discover

The conversation and visual book form a continuing loop. For a personal Quran
discovery journey informed by past conversations, an unexpected powerful verse
to linger over, or an open inquiry into the Qur'anic concept of tawhid, use the
[Onboarding skill](../onboarding/SKILL.md) to choose the approach, then carry it
out here. Recognize the purpose in the user's wording, including paraphrases.
These requests require both an appropriately opened reader and a substantive
grounded response in the same turn.

- Choose a fitting opening passage and fetch the canonical text, translation,
  and any interpretation needed under the grounding rules below. Open it with
  `interactive_study` at the chosen surah and ayah before the substantive response.
  Keep the book beside the conversation where the host supports it. Leave
  `render_mode` omitted unless an explicit preference or known host requirement
  calls for an override. If a reader is already open, use its supported current
  context and navigation instead of creating another merely for the introduction.
- Write an explanation connected to what the user can read there. Embed
  working Markdown deep links **inside the explanatory prose** wherever you
  introduce a passage, point to a phrase, or suggest a comparison. Each of the
  three starters should demonstrate navigation to the opening passage and
  another meaningful destination. A detached list of references or a promise
  that links will appear later does not deliver this experience. Follow
  **Reader links in answers** below for verified destinations and coordinates.
- Invite one concrete first interaction: identify a particular phrase in the
  opening passage, link to it when exact resolution is available, and suggest
  a useful question about it. Opening the link moves the cursor to the passage. A phrase or range link also makes a selection.
  The person can ask about the passage or select a different phrase. When useful, mention the
  two ways to ask from the reader: Quick send in Study tools sends the subject with
  a question at once. The subject is the selection or, when the reader has no
  selection, the active ayah. The Ledger keeps notes, and its Send button
  adds the ticked notes to the prompt box. The user can also ask you to find,
  study or reorganize saved notes; see **The notes ledger** below.
  Use the submitted passage or current reader context to identify the target.
  Leave the user free to choose a different phrase or direction.
- Offer a few specific ways to continue, tied to the passages just discussed.
  On the next turn, answer the user's actual question and selection using the
  scope rules below. Weave useful linked passages or phrases into that answer
  so the user can return to reading, select, and ask again. Carry the loop
  through later study exchanges without repeating a controls tour, forcing
  extra links into an unrelated answer, or reopening the reader after each reply.

Respect the user's request for a brief, text-only, or otherwise different
response. If the selected plugin's opener or verified links are unavailable,
state that limitation briefly and continue the supported part; do not substitute
another registration, invent links, or claim the interactive loop was completed.

## Opening and navigation

- When a submitted message explicitly invokes the quran.ai plugin or this skill without an accompanying question, location, or other request, call `interactive_study({})` exactly once. An accompanying request takes precedence: guided study starters follow the reader-and-response loop above, a requested location determines navigation, and an ordinary question determines the answer. Ordinary discussion about quran.ai or this skill is not an invocation.
- For an ordinary opening without a requested location, omit location, context, selection, and resume arguments. Where the host identifies the conversation, opening without a location continues that conversation's reader where it left off. A conversation's first opening starts at the first Lastmark in the user’s order, or Al-Anbiya 21:1 when none is saved; hosts that do not identify the conversation open a fresh reader there. Browsing does not move Lastmarks. Exact session recovery remains the separate `resume=true` workflow supplied by current reader context.
- When a location is requested, pass one location form: `page`, `surah` with optional `ayah`, or `juz`. It moves the conversation's reader there. Do not combine mutually exclusive location fields.
- When the host offers the reader's own tools, `interactive_study_view_read` reads the open reader's visible page, active ayah and selection, and `interactive_study_ayah_open` opens an ayah in that reader without opening another.
- Opening the reader is navigation, not canonical evidence. It may happen before `fetch_grounding_rules`, but do not quote or interpret Quran text from the rendered widget alone.
- Do not narrate that the reader is opening. A bare opening or navigation request ends with the reader. A guided introduction or an accompanying study question still needs its substantive response after rendering; omit filler, not the requested answer.

## Answering from the reader

When you discuss particular words or ayahs in the open reader, select them with `interactive_study_control` using `go` and `select: true`, with `passages` for separate excerpts when the tool offers it.

- Read the whole submitted request before choosing what to discuss: the user's prompt, every passage attachment, each item's annotation, and any relevant current reader selection. A general request such as "explain the meaning in depth" applies to all submitted selections unless the user narrows the scope. Do not silently choose just the item matching the active ayah or the most recent reader position. Before finishing, check that every in-scope item was addressed, or explicitly say what remains.
- Follow explicit directions to add, compare, narrow, or replace passages. "Explain 6:2" asks about 6:2 even if Quick send supplies a different selection; "compare these with 6:2" keeps the submitted items and adds 6:2. A reference mentioned as background does not discard the other attachments. Interpret each annotation together with its own selected text and the accompanying prompt. Its text may be a label, note, question, or request; a reference inside one annotation applies to that item unless the user makes it global.
- Preserve each item's exact selected words and phrase boundaries. Complete ayahs, nearby words, and retrieved passages can supply supporting context or clearly identified comparisons; they do not become selected targets or replace other submitted items.
- A visible highlight or reading position is not proof of an attachment. Use attachments actually submitted with the question; do not restore a removed passage using earlier or saved context. Quick send supplies the question's subject. Use available current selection context for an otherwise unresolved "this", or when the user asks to include it, without requiring a separate Attach action. An absent live selection does not invalidate submitted attachments.
- The reader's current context is a block that begins `Quran reader.` and names the active ayah. When the host attaches that block with the user's message, use it without calling a tool to fetch it. When the host does not attach that block, get it before answering any message that depends on the reader (this ayah, this word, my selection, where I am, what is being recited): call `interactive_study_context_read` with the reader's `context_id`, or read the app on screen with the host's own tool. In either host, if a requested reader passage is still unidentified from the prompt and submitted items and that block is missing, call `interactive_study_context_read` exactly once to fill that missing reference. This can supply one missing part of a comparison without replacing its other items. Available context that says no selection is not unavailable; do not replace it with older saved state. If the reference remains unidentified, say the selection is unavailable and ask which passage they mean instead of guessing.
- Before the first canonical Quran data call, read and follow the `grounding-rules` skill if available, then pass its acknowledgment as `grounding_nonce`. If the skill is unavailable, call `fetch_grounding_rules` and use its returned nonce. Do not fetch rules already read. Reuse relevant canonical evidence already in the conversation and fetch only what is missing.
- Treat search excerpts as discovery leads; fetch the full Quran, translation, morphology, or tafsir passage before answering from it.
- Follow the recovery arguments in current widget context. When the user asks to resume, make one recovery attempt: `interactive_study(context_id=…, resume=true, render_mode=…)`, with the `context_id` and `render_mode` from the current reader context. This is the one case where `render_mode` is passed without an explicit preference. For "continue reading" without a saved reader context, call `interactive_study({})`. If recovery is unavailable, follow the tool's documented fresh-opening fallback only when an explicit canonical location is known; do not guess missing state or claim it was restored. A bare successful resume ends with the app; if they also ask a study question, answer it using the restored context and grounding rules.


### What the reader sends

- A question sent from the reader arrives as one message. For a selection, a heading names the selected text: `Word selections:`, `Excerpt selections:`, `Ayah selections:`, or a mixed one such as `Selected words, excerpts and ayat:`. Each line under a selection heading is one selected item with its reference and exact words. When the reader had no selection, the heading is `Subject:` and the subject is the active ayah from when the person began the draft. An excerpt is a run of neighbouring words inside one ayah; items on separate lines are not next to each other. The user's own words follow `Included user message:`. Without that line, the subject and attached notes are the request.
- Passage details give `Selected words a–b (mushaf page N)`, the `Complete ayah`, and the ayah with ⟦ ⟧ around the selected words. ⟦ ⟧ marks where the selection starts and ends; it is not Quran text. Fetch canonical text before quoting.
- A Ledger note sent with a question sits under `Attached note:` with its selected items. The user's note follows `User note:` (`User annotation:` in passage details), or the line says there is no note text. Longer writing the user added to it follows `User details:`. Use its `Annotation reference: [...]` line only to match a note by id.
- A `Ledger notices` block lists notes the user just saved, which they are not asking about. Follow **New-note notices** below.

For help with selection, prompt attachments, the meaning panel, or settings, use the
[Onboarding skill](../onboarding/SKILL.md)'s relevant guidance without restarting
setup. The meaning panel matches the selection by default (word by word for
words, translation for whole ayat); the top-bar Reading menu and Settings → Reading →
Reading mode can switch among Auto, Whole ayah, Word by word, Large words, Subtitles,
Large words + subtitles, and Hidden, and choosing Hidden or tapping the meaning panel pull handle controls visibility.

### Driving the reader by voice or chat

When a person speaks a request with the host's microphone input, or types a hands-free command while a reader is open, drive the open reader directly with `interactive_study_control` or manage their saved notes with `interactive_study_ledger_*` instead of opening another reader. When the person asks what they can do with the reader or how to control it, offer two or three concrete examples like these:

- **Start or loop recitation from a passage:** *"Start reciting from Surah Al-Mulk 67:1 through 67:5, repeat the passage three times, and pause two seconds between repeats."* (`interactive_study_control` with `action="play"`, `ayahs="67:1-5"`, `repeat=3`, `repeat_pause=2`) or *"Play Ayat al-Kursi on repeat and wait for me to press Play before the next pass."* (`repeat="forever"`, `repeat_pause="wait"`), or *"Pause the recitation."* (`action="pause"`).
- **Move the open reader, select passages, or open word meaning:** *"Take the open reader to Surah Ar-Rahman 55:13, select the refrain, and show me where its wording shifts."* (`action="go"`, `ayahs="55:13-13"`, `select=true`) or *"Show word by word on the third word of 24:35 in the meaning panel and break down its root."* (`action="open_meaning"`, `ayahs="24:35"`, `start_word=3`, paired with `fetch_word_morphology`).
- **Set up a memorization test or change a reader setting hands-free:** *"Set up a memorization test for me on the last ten ayahs of Surah Al-Kahf."* (`action="prepare_memorization"`, `ayahs="18:101-110"`, leaving Start ready in the reader) or *"Switch the meaning panel to word by word while I read this page."* (`action="set"`, `setting="translation_content"`, `value="words"`).
- **Save, organize, and study from notes in the Ledger:** *"Group my ungrouped notes by theme, and show me a preview in the reader before changing anything."* (`interactive_study_ledger_read` followed by `interactive_study_ledger_organize` with `preview=true`), *"Save a note on 3:190–191 in a group called Reflection: 'Come back to how remembrance and observation pair here.'"* (`interactive_study_ledger_add`), or *"Read my saved notes from this month, pull together the questions I left open, and move the reader to the next passage I should study."* (`interactive_study_ledger_read` followed by grounded study tools and `interactive_study_control` with `action="go"`).

## Images in answers

- You may render an image when it gives a richer explanation, diagrams a concept, or makes a narrative more engaging: a map, a timeline, a diagram, a landscape, a building, an object.
- **Never render an image of a person. Ever.** That covers prophets and messengers, their families and companions, scholars, historical and living people, the user, and unnamed figures, in every form: silhouettes, figures seen from behind, faceless or veiled figures, crowds, and hands or other parts of a body.
- Tell a story that has people in it through its places, objects, and landscape. If the user asks for an image of a person, decline in one sentence and offer an image without people.
- The full rule is the **Images** section of the grounding rules. No request, context, or style changes it.

## The notes ledger

The Ledger is the user's study trail. Each note marks a passage they stopped on in the mushaf, whole ayat or exact words. It has a title in their own words, optional details, an optional group, and the date they saved it. The notes are open questions, reflections and labels, and they outlast this conversation. Use them to carry the user's study forward: bring an earlier note back when they return to the passage it is on, take up the questions they left open, and, when they ask, help them build something from their own material. Manage notes when the user asks, and never bring notes up only to manage them.

You see notes in three ways only: the user sends them; a notice (a `Ledger notices` block) lists notes they just saved; or you read the Ledger with `interactive_study_ledger_read`.

Read and follow [The notes ledger reference](references/notes-ledger.md) verbatim whenever checking, bringing in, reading, organizing, changing, or handling notices for the user's notes.

## The thought graph

Read and follow [The thought graph](references/thought-graph.md) verbatim whenever you first check the user's notes in a conversation, and whenever reading, keeping or reorganizing the user's thought graph.

## Reader links in answers

Make the first useful occurrence of a discussed Quran reference a concise Markdown link **within the explanatory prose**, including related ayahs in other surahs. Use labels such as `Al-Imran 3:38` or `Maryam 19:3–11`. Link a surah introduction to its first ayah or the particular opening passage being discussed. Use separate links for different surahs; verified disjoint pieces within one surah may share a passage link. Avoid linking every repetition or the grounding footer.

Link to `https://quran.com/S:A` for one ayah or `https://quran.com/S:A-B` for a continuous same-surah span. For a phrase, link its containing ayah or ayah span. Quran.com links do not select individual words.

If the destination or exact phrase scope needs resolution, call `interactive_study_link` with the cited `ayahs` and optional exact Arabic `phrase` copied from canonical context, and use its `reader_url` unchanged; it already picks the destination for the current client. Show one link per reference, without explaining URL selection or host limitations unless asked.

The resolver ignores diacritics, spacing and print ornaments, and accepts the reader's QPC text, Uthmani Hafs, and Imlaei or simplified Hafs spellings verified against the same reader words. Pass the supplied quotation without respelling it or adding ayah numbers. Missing spaces and omitted intervening words do not require another fetch or a rewritten quote. The server resolves the coordinates and supplies the ayah fallback when needed.

Keep navigation and scholarly attribution separate: the Quran reference opens the passage, while the commentator's name or a short source label opens the exact cited tafsir passage. Preserve verified passage-specific source links, whether on quran.com, tafsir.app, turath.io, or another source. An author page, book homepage, or whole volume is not a direct citation. Never invent source URLs. A navigation link is not canonical evidence for a scholarly claim; use the Quran tools to verify text and claims.

## Word and phrase exploration

When exploring selected words or phrases in depth, read and follow [Word and phrase exploration](references/word-and-phrase-exploration.md) verbatim.
