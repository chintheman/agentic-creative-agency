# FLUX → Figma Image Embedding (the "loadImage" unlock)

**Proven & screenshot-verified Jul 8, 2026.** This is the mechanism that lets the agent drop a FLUX-generated hero straight into a Figma frame with **zero manual steps** — turning a flat PNG into editable, token-bound design infrastructure. It's what makes the OPTIONAL Figma path actually produce beautiful autonomous output.

MCP server: `mcp-figma-ui` (figma-ui-mcp). Tools: `figma_read`, `figma_write`, `figma_docs`, `figma_rules`. Requires the **Figma UI MCP Bridge plugin running in Figma Desktop** (check with a cheap `figma_read` op like `get_viewport` — if it returns canvas data, the plugin is live).

---

## ✅ The working call

```js
// inside figma_write { code: "..." }
await figma.loadImage("<flux_png_url>", {
  parentId,            // frame/node to place into
  x, y, width, height,
  cornerRadius,        // optional
  scaleMode: "FILL"    // FILL | FIT
});
```

`loadImage` fetches the URL on the **bridge's networked main thread** (not the write sandbox), so a public FAL/Replicate image URL works directly. Returns a node with `.id`.

End-to-end pattern:
```
image_generate (FLUX) → PNG URL
   → figma.loadImage(url, { parentId, width, height, scaleMode:"FILL" })
   → screenshot + vision-verify   ← MANDATORY (see below)
   → [optional] operator refines craft layer in Figma
```

---

## ❌ Two dead ends — do NOT use

1. **`figma.create({ type:"RECTANGLE", fill:{ type:"IMAGE", url, scaleMode:"FILL" } })`**
   Returns `"OK"` with no exception — but the rectangle renders **BLANK/dark**. Silent false positive. The `url` key inside an IMAGE fill is accepted structurally and never fetched.

2. **`figma.createImageAsync(url)`**
   Throws `figma.createImageAsync is not a function`. The native Figma image API is **not exposed** through the bridge proxy, and the write sandbox has **no `fetch`**, so you cannot hand-roll image loading either.

`loadImage` exists precisely because the sandbox can't fetch — it delegates to the bridge main thread. It's documented under `figma_docs { section: "icons" }` (alongside `loadIcon` / `loadIconIn`), not the `api` section — easy to miss.

---

## 🔍 MANDATORY verification — API "OK" ≠ rendered pixels

The `create`-with-IMAGE-fill false positive proves the rule: **a success string from `figma_write` is not evidence the pixels rendered.** After every image embed:

1. `figma_read({ operation: "screenshot", nodeId })`
2. `vision_analyze` the screenshot — confirm the actual image is visible, not blank/grey/broken.

Only then report success. This applies to any visual Figma op, not just images.

---

## figma_docs section map (load before writing)

| section | Contents |
|---------|----------|
| _(none)_ | Quick-start + Critical Rules 0–9 + token defaults — load first |
| `rules` | Rules 10–20 (spacing, radius, shadow, semantic colors, states) |
| `layout` | Auto-layout, button/card/badge/progress/mobile anchoring |
| `api` | create / modify / delete / clone / batch / read + workflow |
| `tokens` | setupDesignTokens, applyVariable, multi-mode |
| `icons` | **loadImage**, loadIcon, loadIconIn, icon library table |

## Sandbox gotchas (bite you mid-build)

- **Isolated per call (BUG-08):** every `figma_write` runs in a fresh sandbox. Re-declare all vars/IDs at the top of each call; you cannot reuse a variable from a prior `figma_write`.
- No `?.`, `??`, object spread `{...}`, `require`, `fetch`, `setTimeout`, `fs`. Use `x ? x.y : null` etc.
- No `figma.getChildren()` / `figma.read()` in the write sandbox — use the `figma_read` tool instead.
- SVG paths: no `H`/`V` commands (use `L`); use ELLIPSE+arcData for arcs, not VECTOR (VECTOR ignores width/height).
- **Batch cap:** `figma.batch([...])` handles ≤50 mixed ops; large scaffolds (40+ elements) time out in a single call — chunk to ≤25–30 elements per `figma_write` and sequence.
- Multi-file: `figma_status` returns a `sessions` array; pin `sessionId` on every call when 2+ files are open, else ops hit whichever tab polled last.

## Autonomous-first placement

Under the autonomous-first thesis (SKILL.md Operating Axioms), Figma is OPTIONAL. Use this embedding path only when the operator will finish the craft layer in Figma. When they won't (the common case), skip Figma entirely — deliver the FLUX render and iterate via the Stage 4 reflexion loop instead.
