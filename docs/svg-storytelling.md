# SVG storytelling

No portfólio pessoal de Lucas, cada etapa da rolagem liga uma parte da bancada. O desafio é fazer a pessoa entender o que mudou, mesmo se ela entrar por uma âncora, voltar pelo teclado ou preferir menos movimento. Use os prompts abaixo para dividir o trabalho e conferir o resultado na tela.

## Case study · Lucas's personal portfolio · 2026-12-13

I coordinated agents in Hermes through Codex CLI. The [execution adapter](../adapters/astra-gsap.md) records the configuration and a small integration example. The following observations come from the portfolio project.

1. **Compose the stage.** Use [design-direction](../skills/design-direction/SKILL.md) to establish silhouette, perspective, lighting and line weight. The desk used a 300 × 240 SVG coordinate system and each of five devices used 240 × 190. Agree on contact points in local coordinates before placing the devices. Transform cable endpoints into stage coordinates with the same scale and translation as their sockets.
2. **Separate progress from movement.** Use [motion](../skills/motion/SKILL.md) to define the sequence. GSAP ScrollTrigger supplies normalized progress. A single renderer resolves the selected step and writes `data-powered` and `data-active`. CSS drives the individual mechanisms. Keep the selected state legible with static highlights and labels when reduced motion is enabled.
3. **Inspect the composition.** Use [visual-qa](../skills/visual-qa/SKILL.md) to compare the resting frame, each station and the finale. The build passed while cables still ended in empty space. I extended the paths beneath opaque equipment shapes, painted the equipment above the cables and visually confirmed the joins.

### State contract

| Step | Scene | Active devices |
| --- | --- | --- |
| 0 | Rest, power off | None |
| 1–5 | Power on, one station in focus | Matching station |
| 6 | Full operation | All five |

For seven equal intervals use `Math.min(6, Math.floor(progress * 7))` for progress in [0, 1]. Give manual input priority. The adapter keeps tracking scroll in the background until the visitor explicitly resumes automatic playback.

### Regression checks

- **Anchor entry.** On mobile, lazy loading shifted the track and the anchor opened at the third step. Measure the actual track against the viewport. Observe the track and the local content above it that can change height. A position change alone need not resize the track. Refresh measurements after layout changes and release the observer, queued frame and trigger on teardown. Reserve media space to reduce anchor drift.

  In the portfolio lab, we opened `#sistemas`, waited for lazy loading to finish and sampled the active step at seven points along the track. At 390 × 844 the sequence changed from `2345666` before the fix to `0123456` afterward. At 1440 × 900 the post-fix sequence was also `0123456`.
- **Keyboard wrap.** With fewer items than columns, adding the item count once can still leave a negative dividend. For a nonempty list use `((index - columns) % count + count) % count` for ArrowUp. With two items, five columns and index zero, focus moves to index one. Skip navigation for an empty list.
- **Interruption.** Select a station manually, scroll across a boundary and resize. Confirm the selection holds. Resume and check that the current scroll step appears immediately.

## Independent offline demo

The companion [SVG inspection machine](../examples/svg-storytelling/index.html) is a standalone miniature built with SVG and JavaScript, without libraries or network access. It has its own artwork and sequence, independent of the portfolio. The demo was tested offline in Chromium.

Run `python3 examples/svg-storytelling/check.py` from the repository root to check structure only. Open the HTML locally in a browser to inspect ticket rejection and return, timing, scroll handoff and keyboard focus.

## Prompts prontos

**Direção de arte**

> Defina o palco de uma bancada com mesa SVG de 300 × 240 e cinco equipamentos de 240 × 190 cada. Descreva a perspectiva, a escala, os pontos de apoio, os conectores e a ordem das camadas. Mostre onde cada cabo entra sob uma forma opaca. Entregue um plano antes de editar.

**Movimento e controle**

> Mapeie a rolagem para repouso em 0, uma estação por vez de 1 a 5 e todas em 6. Separe o progresso dos mecanismos em CSS. Explique como manter a escolha manual durante a rolagem e como retomar o controle automático. Inclua uma versão com movimento reduzido.

**Revisão visual**

> Entre pela âncora com carregamento tardio em 390 × 844 e 1440 × 900. Registre a sequência observada na ida e na volta. Inspecione as pontas dos cabos, interrompa a sequência manualmente e teste ArrowUp com dois itens em cinco colunas. Separe evidência visual, testes estruturais e pontos que ficaram sem verificar.
