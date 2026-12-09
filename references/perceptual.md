# Perceptual Layer: Mood · Trace · Critique

Adapted from [Owl-Listener/perceptual-protocols](https://github.com/Owl-Listener/perceptual-protocols)
(MIT). The commercial-cover workflow plus `visual-system.md` are the **procedural** half of this skill —
*how* to build a cover. This file is the **perceptual** half — *how a cover should feel*.

Read this file only when the request carries perceptual intent:

- the user supplies a `mood.md` or a moodboard whose job is to define a feeling;
- the user describes how the cover should *feel* (warm, restrained, maximal, clinical...),
  not only what it should contain;
- the user supplies an existing cover/KV and asks to capture or match its mood (trace);
- the user asks to evaluate a generated cover against a brief (critique).

If none of the above apply, skip this file and use the default visual system.

## Precedence (absolute)

Hard contract and title fidelity > explicit user instructions > mood/perceptual brief >
default visual system.

A mood brief may shape the design concept, palette temperature and field choice, typography
character, finish texture, composition family, and the rhythm of the single main headline. It may **never**:

- alter, reorder, or paraphrase the exact main title;
- introduce a logo, near-logo, or wordmark the user did not supply;
- unlock or restyle a supplied product image;
- authorize post-generation text compositing;
- override the one-pass generation contract or the 1920x1080 PNG delivery.

If a mood brief demands any of those, surface the conflict in one short question instead of
silently violating either side.

## Mood intake

Trigger: a `mood.md`, an annotated moodboard, a reference collection explicitly framed as
feeling-direction, or a plain-language feeling description.

Read the material as a **perceptual brief**, not a literal layout spec. Extract:

1. **Essence** — the overall feeling in 2-3 evocative sentences.
2. **Colour** — temperature, palette (hex where visible), contrast, saturation.
3. **Typography character** — personality, weight distribution, density.
4. **Space & layout rhythm** — generous / dense / asymmetric; scale relationships.
5. **Texture & material** — surface quality, finish, material references.
6. **Emotional register** — how the viewer should feel; cultural touchpoints.
7. **Anti-references** — what the cover must explicitly NOT feel like. These are first-class
   signal, often more useful than the positive direction.

Route the extraction into the generation prompt:

- essence + emotional register → `Design concept` and `Lighting/mood` fields;
- colour temperature/palette → `Color palette` field (still subject to the title-color
  legibility rules in the prompt rules: pick the title color after the dominant field is set);
- typography character → `Typography` / `Typography concept` fields (the type gesture must
  still be product-derived and the exact title must stay readable);
- texture/material → `Finish texture` field;
- space rhythm → choice among the four composition types in the visual system;
- anti-references → merge into the `Avoid` field verbatim where expressible.

The mood brief overrides *default* visual-system choices (composition type, finish, dominant
field), but it does not override brand-adaptive color logic, the title-color selection rules,
or any hard-contract clause.

When the user gives only a feeling description (no file), distill it internally into the same
seven fields; do not ask the user to fill a template.

## Trace mode

Trigger: the user supplies an existing cover/KV/artwork and asks to capture its mood, or asks
for a new cover "in this mood."

Cold-read the artifact — describe what it does perceptually, not what it literally depicts —
and internally produce a trace reading with:

1. **Mood summary** — one paragraph of what the artifact feels like.
2. **Implied qualities** — each anchored to a specific observable element (typography choice,
   spacing, color temperature, materiality, ornament or its absence, copy voice). No floating
   adjectives.
3. **Implied anti-references** — what this artifact is deliberately NOT doing; what would feel
   wrong here. This is the most useful part of the reading.
4. **Choices that produce the mood** — the specific decisions worth carrying over.
5. **Confidence** — flag anything that might be accidental rather than intentional; do not
   invent qualities the artifact does not show.

Then route the reading back into the normal workflow:

- if the new cover should match the traced mood, treat the trace reading as the mood brief and
  proceed through the reference-mode selector (typically high-fidelity visual mode, with the
  hard contract intact);
- if the traced artifact conflicts with the exact title, the locked-product rule, or 16:9
  readability, fall back to rules-first mode and say so in one line.

## Critique mode

Trigger: the user asks to evaluate a generated cover against a brief ("这个感觉对吗 / critique
it / does it land"), or the request explicitly framed the cover with a mood brief.

Produce an anchored, two-sided critique:

- **Verdict** — 1-3 sentences on how well the cover lands against the brief.
- **What's working** — by quality, with the specific element that carries it.
- **What's not working** — by quality, each with: where, the mismatch vs the brief, and one
  concrete suggested move for the next generation.
- **Tensions** — places where the brief itself was ambiguous or self-conflicting.
- **Uncertainties** — grade confidence honestly.

Rules:

- Critique informs; it never triggers silent regeneration. Deliver the critique and wait for
  the user to request the next generation (this matches the no-auto-retry hard contract).
- If nothing works, say so and consider whether the brief itself was unachievable — sometimes
  the gap lives in the intent, not the output.
- Keep the critique short. It is a steering instrument, not an essay.

## Triangulation (optional validation)

For stronger validation of whether a brief actually survived into the output:

1. Generate the cover from the mood brief.
2. Cold-read the generated cover using the trace protocol above, deliberately *without*
   leaning on the brief's vocabulary — reach for words based on what is visible.
3. Compare the cold reading with the mood brief, quality by quality.

Where the two agree, the brief translated into output. Where they diverge, the diverging
qualities are exactly the ones the cover failed to deliver — each one becomes a concrete
adjustment for the next user-requested generation. Report divergences only when the user asks
for validation; otherwise keep the handoff short.
