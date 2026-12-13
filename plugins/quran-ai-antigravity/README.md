# quran.ai

The official [quran.com](https://quran.com) AI study companion for Antigravity from
[Quran Foundation](https://quran.org) (`quran.org`). Ground Gemini's responses
in verified Arabic Quran text, translations, classical and contemporary tafsir,
and deep Quranic language analysis—grammar, root morphology, word-by-word
meaning, and Quran-wide concordance—to take your Quranic study to the next
level. Everything comes directly from [quran.com](https://quran.com) and
[quran.org](https://quran.org)'s canonical sources, so Gemini answers from
verified texts instead of from memory, cites every edition, and links every
referenced ayah.

Open the interactive Mushaf reader in Antigravity to immerse yourself in
next-generation AI-powered Quran study: read the printed page, control
verse-by-verse recitation and repeat loops by voice or chat, select exact words
or passages to explore, practice memorization, and organize reflections in your
study notes ledger. Study works immediately without an account; signing in with
your quran.com / Quran Foundation account is optional to sync saved notes, saved
places, and reader settings across conversations.

## What's included

- **quran.ai connector**: the remote MCP server at `https://quran.ai/mcp`, bundled in `mcp_config.json`. It provides
  Quran, translation, and tafsir search and retrieval, word morphology and
  concordance, edition listings, and the interactive reader.
- **Grounding rules skill**: tells Gemini how to quote, cite, and attribute
  Quran text, translations, and tafsir faithfully, and how to link cited ayahs
  and tafsir passages. It also keeps scholarly interpretation separate from
  Gemini's own reflection.
- **Interactive study skill**: opens the reader, follows your selections in it,
  and keeps the study loop going: read, select, ask, discover.
- **Onboarding skill**: three ways to begin (a personal discovery journey, an
  unexpected verse for reflection, or an open inquiry into the Qur'anic concept
  of tawhid, Islamic monotheism), plus help with the reader's controls and settings.

## Use it

After installing and enabling the plugin in Antigravity, the bundled `quran-ai`
MCP server connects automatically. No account is needed to study. Signing in with a Quran
Foundation account is optional and keeps your notes, saved places, and reader
settings across conversations. Then ask Gemini things like:

- "Open the Quran reader at Surah Al-Kahf."
- "Take me to an unexpected, powerful Quran verse; help me linger, reflect, and notice more."
- "Explore the Qur'anic concept of tawhid, Islamic monotheism, and let my honest follow-up questions guide where we go next."
- "Start reciting from Surah Al-Mulk 67:1 through 67:5, repeat three times, and pause two seconds between repeats."
- "Group my ungrouped notes by theme, and show me a preview in the reader before changing anything."
- "What do the classical tafsirs say about 2:255?"
- "Find where the Quran talks about patience, with sources."

Answers link each cited ayah to quran.com.

## Data

The plugin's skills are instructions only. They run no code and send nothing
on their own. Every request goes through the quran.ai connector to the hosted
service at `https://quran.ai/mcp`. The service uses what it receives to answer
you, to keep itself running, and to see how much it is used:

- The service receives the tool inputs your AI client sends, such as verse references,
  search terms, note text, and your reader selections. Its logs record each
  tool request with its inputs, so that it can run and its faults can be found
  and fixed. A separate diagnostic record keeps each tool request with the
  full result it returned for at most 12 hours, to find faults and to draw
  the samples below. The operator reads hourly summaries of the logs and of
  that record: how many requests each tool receives and from which AI app,
  how often the reader is opened, and a few sampled search queries, tafsir
  editions, passages and word lookups with personal material removed. The
  summaries, samples included, are kept until the operator deletes them.
- To answer a search, the service sends your search text to Google's Gemini
  API to match passages by meaning. To rank word-concordance results, it may
  send the Arabic word and matching verse text to Voyage AI.
- The reader saves your page, selection, and options so it can return you to
  your place. The service deletes that saved place 180 days after its last
  change.
- If you sign in with a Quran Foundation account, the service keeps your
  notes, saved places, and settings for you under your account, with the
  email address, name, and other profile details Quran Foundation provides,
  until they are deleted.
- When you use the reader's listening feature, your browser processes your
  voice on your own device. Your audio is never sent to the service. The
  listening page sends your open reader only the matched word positions, the
  page and selection to show, and memorization-test results. The service
  holds the latest of these in memory until your reader collects them, for
  at most 30 minutes after listening stops.
- The service stores feedback or a reader bug report only when you ask Gemini
  to send feedback or press Send in the reader.

The reader loads Quran page fonts and recitation audio from Quran Foundation's
servers. The service shows no advertising, builds no profiles of you from your
content, and doesn't sell personal information. Full details and retention
periods are in the [privacy policy](https://quran.ai/privacy), and use of the service is
governed by the [terms of service](https://quran.ai/terms). Send privacy
questions or deletion requests to nour@quran.com. For help, see the
[documentation](https://quran.ai/documentation) and
[support](https://quran.ai/support).

## Sources and license

This Antigravity plugin package (`plugins/quran-ai-antigravity`)—its manifest,
MCP connection config, and Markdown skill instructions—is licensed under the
Apache License, Version 2.0; see [LICENSE](LICENSE) and [NOTICE](NOTICE).

The Apache-2.0 license covers this plugin package only:

- **Quran text, translations, tafsir, morphology, fonts, and recitation audio**
  come from Quran Foundation projects, including [quran.com](https://quran.com),
  and remain with their respective authors, translators, and publishers. The
  text of the Quran is the word of Allah and is not subject to copyright.
- **The quran.ai MCP server and interactive reader software** remain licensed
  separately under the Quran Foundation General Public License (QFGPL) 1.0 in
  the repository root [LICENSE.md](https://github.com/quran/quran-mcp/blob/master/LICENSE.md),
  and use of the hosted service at `https://quran.ai/mcp` is governed by the
  [terms of service](https://quran.ai/terms).
- **Trademarks:** Under Apache-2.0 Section 6, this license does not grant
  permission to use the `quran.ai`, `quran.com`, or `Quran Foundation` names,
  trade names, or logos (including `assets/logo-mint-on-navy.svg`).
