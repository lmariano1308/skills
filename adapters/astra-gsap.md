# Astra and GSAP adapter

Este adaptador registra como o trabalho foi dividido no portfólio de Lucas e traz um exemplo pequeno para testar a prioridade do controle manual.

In the [portfolio case](../docs/svg-storytelling.md) on 2026-12-13, Hermes coordinated agents through Codex CLI with `gpt-6.3-astra` and `model_reasoning_effort = "low"`. This is a historical configuration. Model access and supported settings may vary.

## Briefing reutilizável

> Objetivo: explique [processo] em uma cena SVG para [público]. Trabalhe apenas em [escopo autorizado]. Antes de editar, confirme a aprovação das alterações. Coordene frentes de palco, arte e interação. Combine escala, encaixes, camadas e identificadores antes da integração. Use uma mesa de 300 × 240 e cinco equipamentos de 240 × 190 como referência. Reserve o passo 0 para repouso, 1 a 5 para estações individuais e 6 para todas juntas. Use ScrollTrigger para medir progresso e CSS para animar mecanismos. Preserve a escolha manual até a retomada explícita. Teste entrada por âncora, conteúdo tardio, teclado, movimento reduzido e desmontagem. Entregue evidências por tamanho de tela e liste o que não conseguiu verificar. Não publique nem instale dependências.

## Minimal integration

Place this fragment after GSAP and ScrollTrigger are available as globals in the host page. It uses native buttons as station indicators. The same attributes can drive inline SVG groups. Wrap the variable-height content above the track in `#intro` so its size changes can trigger fresh measurements.

```html
<style>
  #panel [data-active="true"] {
    outline: 3px solid currentColor;
    outline-offset: -3px;
  }
  @media (prefers-reduced-motion: no-preference) {
    #track { height: 400vh; }
    #panel { position: sticky; top: 0; }
    #panel [data-active="true"] span {
      display: inline-block;
      animation: inspect 800ms ease-in-out infinite alternate;
    }
    @keyframes inspect { to { transform: translateY(-2px); } }
  }
</style>
<section id="story">
  <div id="intro"><!-- Late-loading content above the track --></div>
  <div id="track">
    <div id="panel">
      <button type="button" data-step="0">Rest</button>
      <button type="button" data-step="1"><span>1</span></button>
      <button type="button" data-step="2"><span>2</span></button>
      <button type="button" data-step="3"><span>3</span></button>
      <button type="button" data-step="4"><span>4</span></button>
      <button type="button" data-step="5"><span>5</span></button>
      <button type="button" data-step="6">All</button>
      <button type="button" data-resume>Resume scroll</button>
      <output></output>
    </div>
  </div>
</section>
<script>
  gsap.registerPlugin(ScrollTrigger);

  function mountStory(root) {
    const track = root.querySelector("#track");
    const panel = track.querySelector("#panel");
    const stations = panel.querySelectorAll("[data-step]");
    const status = panel.querySelector("output");
    let manual = null;
    let automatic = 0;
    const resume = panel.querySelector("[data-resume]");
    const motion = window.matchMedia("(prefers-reduced-motion: no-preference)");
    let stopScroll;

    function render() {
      const step = manual ?? automatic;
      panel.dataset.powered = String(step !== 0);
      for (const button of stations) {
        const station = Number(button.dataset.step);
        const active = step === station || (step === 6 && station > 0);
        button.dataset.active = String(active);
      }
      status.value = (motion.matches && manual === null ? "Scroll " : "Manual ") + step;
    }

    function sync(self) {
      automatic = Math.min(6, Math.floor(self.progress * 7));
      render();
    }

    function select(event) {
      const button = event.target.closest("button");
      if (!button) return;
      manual = button.hasAttribute("data-resume") ? null : Number(button.dataset.step);
      render();
    }

    panel.addEventListener("click", select);
    function startScroll() {
      let frame = 0;
      const trigger = ScrollTrigger.create({
        trigger: track,
        start: "top top",
        end: "bottom bottom",
        onUpdate: sync,
        onRefresh: sync
      });
      sync(trigger);
      const observer = new ResizeObserver(() => {
        cancelAnimationFrame(frame);
        frame = requestAnimationFrame(() => trigger.refresh());
      });
      observer.observe(root.querySelector("#intro"));
      observer.observe(track);
      return () => {
        observer.disconnect();
        cancelAnimationFrame(frame);
        trigger.kill();
      };
    }

    function configure() {
      stopScroll?.();
      resume.hidden = !motion.matches;
      stopScroll = motion.matches ? startScroll() : undefined;
      render();
    }

    motion.addEventListener("change", configure);
    configure();
    return () => {
      motion.removeEventListener("change", configure);
      stopScroll?.();
      panel.removeEventListener("click", select);
      resume.hidden = false;
      delete panel.dataset.powered;
      for (const button of stations) delete button.dataset.active;
      status.value = "";
    };
  }

  const disposeStory = mountStory(document.querySelector("#story"));
  window.addEventListener("pagehide", disposeStory, { once: true });
  window.addEventListener("pageshow", event => {
    if (event.persisted) {
      const dispose = mountStory(document.querySelector("#story"));
      window.addEventListener("pagehide", dispose, { once: true });
    }
  });
</script>
```

The trigger measures the track from its top reaching the viewport top to its bottom reaching the viewport bottom. For a component host, replace the page lifecycle block with a mount call and invoke its returned disposer before removing the component. Test a manual selection across a refresh, then resume at the current position. With reduced motion enabled, verify that the panel stays in normal flow, the track fits its content and the buttons still select every step from Rest to All. Resume scroll is hidden while scroll tracking is off.
