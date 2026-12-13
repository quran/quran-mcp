# Plugins

quran.ai is available in Claude, ChatGPT, and Google Antigravity. Every plugin connects to the hosted MCP server at `https://quran.ai/mcp` (with `https://mcp.quran.ai` retained for existing Claude connectors) and uses the same three study skills: grounding rules, interactive study, and onboarding.

| Folder | Covers | Purpose |
|--------|--------|---------|
| [`quran-ai/`](quran-ai/) | quran.ai Claude plugin | Clean 9-file Claude plugin bundle (`.claude-plugin/plugin.json`, `.claude-plugin/icon.png`, `.mcp.json`, `README.md`, `LICENSE.md`, and the three skills), licensed under QFGPL 1.0. |
| [`quran-ai-antigravity/`](quran-ai-antigravity/) | quran.ai Antigravity plugin | Clean 14-file Google Antigravity Marketplace plugin bundle (`plugin.json`, `mcp_config.json`, `README.md`, `LICENSE`, `NOTICE`, padded SVG logo, and the three skills). The plugin package is licensed under Apache-2.0 while Quran text, translations, tafsir, Quran Foundation trademarks, the quran.ai MCP server, and the interactive reader remain outside Apache-2.0. |

## Get quran.ai

- **Claude:** add the [quran.ai connector](https://claude.ai/directory/connectors/quran-ai)
  from Claude's directory. The plugin, which adds the skills, is listed there
  once it is published.
- **ChatGPT:** add the
  [quran.ai app](https://chatgpt.com/plugins/plugin_asdk_app_69aca72176f4819197186bc55da38fe0).
- **Google Antigravity:** install `plugins/quran-ai-antigravity` or add quran.ai from the Antigravity Marketplace once listed.
- **Any other MCP client:** connect to `https://quran.ai/mcp`.
