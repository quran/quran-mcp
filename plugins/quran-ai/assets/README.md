# Plugin artwork

These files are copied byte-for-byte from the canonical brand exports in
`src/quran_mcp/assets/branding/` under the same descriptive `logo-<foreground>-on-<background>[-<size>]`
filenames. The portable manifest references `logo-mint-on-navy.svg` (the
approved 512px mint calligraphy on a navy rhombus) as `logo`, `logoDark`, and
`composerIcon` inside `extensions.com.openai.interface`. The production package
builder substitutes the matching 512px `logo-mint-on-navy-512.png` for `logo`,
`logoDark`, and `composerIcon`. The package builder includes the artwork and verifies every
referenced path. The server's 20px monochrome sidebar entrypoint marks are
served directly by the MCP server from `src/quran_mcp/assets/branding/mark-*.svg`
and are omitted from this folder so every packaged image meets the 48px minimum
edge requirement.

| File | Covers | Purpose |
|---|---|---|
| `logo-mint-on-navy.svg` | Plugin listing and composer, both appearances | Approved 512px vector navy rhombus (`#00163D`) with mint (`#2CE4AE`) artwork and transparent exterior. |
| `logo-mint-on-navy-512.png` | Raster plugin listing fallback, both appearances | Approved 512px PNG navy rhombus with mint artwork and transparent exterior. |
| `logo-white-on-black-512.png` | Light host appearance | 512px black rhombus with white artwork. |
| `logo-white-on-black.svg` | Light host appearance | Vector rendition of the black rhombus with white artwork. |
| `logo-black-on-white-512.png` | Dark host appearance | 512px white rhombus with dark ink artwork. |
| `logo-black-on-white.svg` | White-rhombus variant and study skill source | Vector rendition of the white rhombus with dark ink artwork; copied to `skills/interactive-study/assets/icon.svg`. |
| `logo-navy-on-mint-512.png` | Inverse fallback and large server identity | 512px mint rhombus with navy artwork. |
| `logo-navy-on-mint.svg` | Inverse fallback vector | Vector rendition of the mint rhombus with navy artwork. |
| `logo-navy-on-mint-128.png` | Small server identity | 128px mint rhombus with navy artwork. |
| `logo-navy-on-mint-96.png` | Legacy high-DPI composer slot | 96px mint rhombus with navy artwork. |
| `logo-navy-on-mint-48.png` | Legacy composer slot | 48px mint rhombus with navy artwork. |
