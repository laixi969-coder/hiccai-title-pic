---
name: hiccai-title-pic
description: 为品牌、产品与营销提案生成商业 Key Visual 风格的 1920×1080 PNG PPT 封面；默认交付一张完整成片，也可在用户明确要求时交付同一视觉母版的文字版与无文字版。适用于商业提案封面、品牌主视觉、产品上市、Campaign、联名企划、营销手册与方案开场页等需求，也支持从官方品牌页面自主挑选真实产品并制作产品封面。必须逐字保留用户提供的主标题，并在同一次图像生成中完成标题、主体、字体、构图与场景的整体设计。当请求携带感觉意图时（mood.md/情绪板/气质描述/匹配已有封面氛围/对照brief评估），启用内置感知层（mood摄入·trace冷读·critique评估）。
---

# Hiccai Title Pic

把用户提供的准确标题与品牌、产品或营销主题，转化为一张可以直接使用的商业
Key Visual 风格演示封面。按照 [references/visual-system.md](references/visual-system.md)
中的视觉体系完成设计，并在生成前完整阅读该文件。当用户指向一个参考文件夹、画板或
参考库而不是单张图片时，再阅读 [references/reference-library.md](references/reference-library.md)
并先完成参考库分流。

当请求携带「感觉意图」时——用户提供了 mood.md / 情绪板、描述了封面应有的气质、
要求匹配某张已有封面/KV 的氛围，或要求对照 brief 评估成片——先阅读
[references/perceptual.md](references/perceptual.md)（mood 摄入 / trace 冷读 / critique
评估三个协议），再进入正常流程。其余情况跳过该文件。

## Hard contract

- Limit the skill to brand, product, and marketing-proposal covers.
- Deliver one final PNG at 1920x1080 by default. When the user explicitly requests a text/no-text
  pair, deliver exactly two 1920x1080 PNGs derived from the same visual master.
- Generate the scene, subject, title, and typography together in one image-generation pass when no
  protected supplied product pixels are involved. The title must be part of the generated key
  visual, not a later overlay.
- Make custom-designed typography a core visual device. Derive one legible type gesture from the
  product's physical code, package geometry, material, ritual, or brand behavior; do not settle for
  a generic title box or the same treatment across a batch.
- Do not composite, add, replace, redraw, or correct cover text after generation. For an explicitly
  requested pair, the only permitted exception is removing the generated cover typography from a
  duplicate of the completed text master to create the no-text companion.
- Preserve the user's main title character-for-character. Adjust only line breaks, size, tracking,
  and placement.
- Allow the main subject to cover a small portion of the title only when the remaining letterforms
  stay unambiguously readable.
- Do not generate a logo, near-logo, or trademark when the user has not supplied a logo asset.
- Do not bundle original style-reference images. Accept user-supplied visual references and route
  them through the reference-mode selector below.
- Always use a user-supplied reference image or product image in the reference workflow; never
  silently replace it with a generic image, a web substitute, or an invented reconstruction.
- Do not create or modify a PPTX file.
- Do not automatically regenerate because of a typo or aesthetic weakness. Deliver the first
  completed version, report any visible issue briefly, and let the user choose whether to retry.
- Apart from the paired-output typography-removal exception, allow only deterministic
  center-cropping and resizing after generation to reach 1920x1080.
  Normalization may scale or crop the completed canvas, but never edit inside a locked supplied
  product region or crop away essential product content.
- Treat any supplied vehicle, product, or packaging image as an immutable product asset by default,
  even when the user does not repeat “pixel-identical.” Use the supplied file, preserve the product
  pixels and all defining identity details, and do not redraw, retouch, recolor, relight, reshape,
  re-proportion, reconstruct labels, or substitute a different model/package/colorway.
- Use pixel-locked product-asset mode automatically for a supplied product image. Only use a
  generative identity recreation when the user explicitly allows the supplied product to be
  reinterpreted.
- If the user simultaneously requires the supplied product image to remain unchanged and forbids
  layering/compositing, explain that exact pixel preservation and all-in-one generative rendering
  conflict; ask which constraint has priority instead of silently violating either one.
- When the user asks to choose brands/products or search online, use official brand/product pages
  for identity facts and reference images. Social or marketplace imagery may inspire direction but
  must not be the sole source of product truth. Report the official source URLs with the handoff.

## Intake

Require:

1. The exact main title.
2. A short theme describing the brand, product, campaign, or proposal.

When the user asks for autonomous product selection or online research, collect one official
product reference per cover before prompting. Keep a small source ledger of brand, model, official
URL, and local reference filename so product identity can be checked after generation.

Ask only the clarification that is materially needed:

- When a real brand or real product is involved and no product image was supplied, ask whether the
  cover must faithfully reproduce the actual package/product or may use a conceptual product
  visual. If a product image was supplied, assume faithful reproduction and do not ask permission
  to alter it.
- Ask the user to choose commercial photography, photoreal product rendering, illustration, 3D,
  or collage when the medium is not already clear. If the user has no preference, default to
  commercial photography or photoreal product rendering.

Treat supplied images by role:

- Product/package image: mandatory locked product asset; use the supplied file and preserve its
  product pixels unchanged.
- Logo file: optional logo asset. Include it only when supplied and keep it small.
- Visual-direction image: mandatory art-direction reference for composition, camera, palette,
  lighting, material effect, typography rhythm, or overall visual direction. Use it as a reference;
  do not silently discard it.
- Hybrid image: both a product-identity reference and a visual-direction reference.
- Locked product asset: the actual vehicle/product pixels that must remain unchanged while the
  surrounding background, crop, typography, and graphic system are designed around them.
- Mood brief: a supplied `mood.md`, moodboard, or plain feeling description that defines how the
  cover should feel. Route it through [references/perceptual.md](references/perceptual.md); it
  shapes concept, palette, typography character, finish, and composition family, but never the
  exact title, logo policy, locked product pixels, or one-pass contract.

When the user points to a reference folder or collection, do not treat the whole collection as one
style reference. Read [references/reference-library.md](references/reference-library.md), resolve
the exact folder and hierarchy, sample 3-8 relevant items, classify them, and select one dominant
visual family before prompting. Exclude data slides, UI/web screenshots, phone mockups, and long
deck strips from primary cover direction unless the user explicitly asks to borrow that structure.
Use the selected items for art direction only; never bundle the entire collection or copy its unique
copy, logos, charts, or page structure.

When an image shows the actual featured vehicle or product, select **locked product-asset mode**
automatically. Use any accompanying visual-direction image only for the surrounding composition,
lighting, palette, graphic system, and typography; never let it authorize changes to the supplied
product pixels.

After the necessary inputs are clear, generate immediately. Do not show a prompt draft or design
plan for approval.

## Reference-mode selector

Choose one mode before building the prompt. Follow an explicit user instruction first.

1. **Locked product-asset mode**
   - Use automatically whenever the user supplies a product, vehicle, garment, or packaging image;
     an explicit “unchanged” request strengthens this rule but is not required.
   - Keep the supplied product image as the literal source asset. Do not regenerate, restyle,
     relight, recolor, clean up, redraw, reshape, or reconstruct the protected product region.
   - If the user also forbids cutout, layering, or post-compositing, stop before generation and ask
     whether exact source-pixel preservation or all-in-one generative rendering has priority. Do
     not switch to a generative recreation without explicit permission.
   - Keep all visible product pixels and identity details unchanged. Design only the background,
     layout, title, supporting graphics, and permitted crop around the locked asset.
   - Do not use generative restyling, relighting, logo reconstruction, label cleanup, or product
     completion on the locked region. Embedded product logos and wordmarks are protected identity,
     not optional decoration.
   - If the asset cannot fit the requested composition without changing the product, preserve the
     product and adjust the composition; request a better product asset only when necessary.
2. **High-fidelity visual mode**
   - Use when the user says to fully follow, closely match, or retain the reference's visual effect.
   - Also use automatically when the reference is already a polished key visual, matches the
     requested category and medium, and can accommodate the exact title in 16:9.
   - Preserve the reference's composition axis, camera/framing, dominant palette, lighting,
     material/effects, depth relationships, typography rhythm, and copy density as closely as the
     new subject and title allow.
   - Let the reference override this skill's default composition type, pure-color field,
     signature-device behavior, and perimeter-copy density when fidelity requires it.
3. **Hybrid mode**
   - Use when the same image supplies recognizable product identity and strong relevant art
     direction.
   - Preserve product identity plus the three to five most important visual cues from the
     reference. Use the default visual system only to resolve missing areas.
4. **Identity-only mode**
   - Use only when no actual product pixels were supplied and the reference is a factual identity
     cue that the user explicitly allows the generator to recreate.
   - Preserve identity and appearance, then design with the default visual system.
5. **Rules-first mode**
   - Use when the reference is low quality, unrelated to the requested category, conflicts with
     title readability or 16:9 delivery, or would weaken the brand/product story.
   - Use the reference only for factual subject cues and apply the default visual system.

Single-pass official-product fidelity is not a substitute for a supplied product asset. Use it only
when the user explicitly authorizes generative recreation; it never authorizes changing or
silently replacing a supplied product image.

If two modes remain materially plausible and would produce visibly different covers, ask exactly
one short question: "`这张图主要参考产品本身，还是整体视觉效果？`" Otherwise decide automatically.

For a reference collection, carry one primary visual family and at most two supporting cues. Do not
combine editorial collage, immersive stage, duotone campaign, and brand-system framing into a new
generic pile of decoration. Let the requested brand, product, and title choose which cues survive.

High-fidelity means close art-direction transfer, not literal duplication. Replace the reference's
unrelated brand, product, title, slogan, claims, and standalone logos unless the user supplied and
authorized those exact elements. Do not copy unique advertising copy or reproduce the whole source
image pixel-for-pixel. Visible logos, labels, and wordmarks that belong to the supplied featured
product are subject-identity cues: preserve them closely and never replace them with invented or
near-logo marks. In explicit locked product-asset mode, preserve them pixel-identically.

## Paired text/no-text output

Use this mode only when the user asks for both versions.

- Build one visual master so the product, background, lighting, crop, color, and graphic device are
  identical in both files.
- Generate version A first with the exact title, approved perimeter copy, subject, and scene
  integrated together in the same image-generation pass.
- Normalize version A once to 1920x1080, duplicate that completed text master byte-for-byte, and
  remove only the generated cover title, subtitle, perimeter copy, and decorative typography from
  the duplicate to create version B. Never create the no-text image first and add text later.
- Preserve text and logos physically embedded on the featured product; they are not cover
  typography and must not be removed.
- Never generate, enhance, relight, resize, or color-grade the two versions separately. Never make
  two independent generations that drift in subject appearance or composition.
- Require pixel identity outside the declared title and perimeter-copy rectangles. A merely similar
  vehicle, background, crop, light, or color treatment is a failure.
- If removing cover typography would require altering the subject or an embedded product identity
  detail, choose a safer title position in the original generation or report that a clean companion
  cannot be made without violating subject fidelity.
- Name the files clearly with `-text` and `-no-text` suffixes and verify both are PNG at 1920x1080.

## Build the generation prompt

Use the built-in image-generation tool in generate mode. Do not use the API/CLI fallback merely
for output-size control.

Construct a compact production prompt with these labeled fields:

```text
Use case: ads-marketing
Asset type: finished 16:9 PPT cover
Primary request: <brand/product/marketing theme>
Reference mode: <locked product-asset | high-fidelity visual | hybrid | identity-only | rules-first>
Supplied reference usage: <literal locked product asset | visual-direction reference | no supplied image>
Reference cues to preserve: <composition, camera, palette, lighting, effects, type rhythm>
Design concept: <one sentence connecting a brand code to the theme>
Signature device: <one distinctive spatial or graphic move>
Subject: <one hero subject>
Style/medium: <confirmed or default medium>
Composition/framing: <one selected composition type>
Layering: <background atmosphere, graphic/type middle layer, hero foreground>
Lighting/mood: <commercial key-visual lighting and tone>
Finish texture: <clean | subtle fine grain | soft atmospheric haze | grain + restrained halation>
Color palette: <brand-adaptive dominant field, adaptive high-contrast title color, 1-2 accents>
Typography: <asymmetric display-title rhythm with 2-3 scale tiers>
Typography concept: <one product-derived, legible letterform operation>
Text (verbatim): "<exact main title>"
Perimeter copy: <2-4 short auxiliary text clusters with exact strings and positions>
Constraints: <logo policy, title fidelity, readability, single-cover contract>
Avoid: <visual and factual failure modes>
```

Apply these prompt rules:

- Before writing the prompt, silently state a one-sentence design concept in the form
  "`<brand code>` becomes `<spatial device>` to express `<theme>`." If that sentence is generic or
  could describe any brand, rethink it before generating.
- In high-fidelity visual mode, derive the signature device and composition from the supplied
  reference. In other modes, use exactly one signature device derived from the brand or product:
  for example a contour, ribbon, cap edge, ingredient shape, material texture, serving ritual, or
  package geometry. Do not add unrelated decoration merely to make the image busy.
- In high-fidelity visual mode, preserve the reference's composition. Otherwise choose exactly one
  primary composition type from the visual-system reference.
- If a user-supplied product image exists, explicitly state that the supplied product pixels are
  locked and must be used literally; design the scene around them. If a user-supplied visual
  reference exists, name the exact cues being carried over so the image is not ignored.
- If a reference collection was used, name the selected reference items or source paths in the
  handoff and summarize the one primary family plus the cues retained.
- Use one dominant hero subject rather than a collection of unrelated objects.
- Build three readable depth layers: atmospheric background, typographic/graphic middle layer, and
  hero foreground. Make at least one element cross between layers.
- Create controlled asymmetry, scale contrast, and one area of deliberate negative space. Avoid
  defaulting to a centered product over an evenly filled wall of same-size text.
- Split the exact title into two or three sequential units when useful, and give them visibly
  different scale, width, or alignment. Never reorder or alter the characters.
- For a designed-font request, name the physical source of the type gesture before prompting and
  keep it singular: sound-wave gaps, controller-button cut-outs, foil-head grooves, instant-film
  margins, speaker slats, espresso-crema curves, or an equally specific product code. The gesture
  may distort width, spacing, stroke texture, or alignment, but must not make Chinese characters
  ambiguous.
- When generating multiple covers, create a small typography matrix first: one exact title and one
  different product-derived type gesture per cover. Reuse the hard constraints, not the same font
  treatment.
- Add 2-4 short perimeter-copy clusters by default unless the user explicitly requests a minimal or
  text-only-main-title cover. In high-fidelity visual mode, match the reference's copy density:
  reduce or omit perimeter copy when adding it would weaken fidelity. Use microcopy to create edge
  rhythm and a coordinate-system feel, not to explain the whole proposal.
- Write each perimeter string before calling the image tool and quote it verbatim in the prompt.
  Use only neutral words derived from the supplied theme: an available year or season, a short
  category descriptor, or a concise English phrase such as `SUMMER CAMPAIGN` or
  `MARKETING PLAYBOOK`. Do not invent brand claims.
- Keep each cluster to at most 12 Chinese characters or 2-4 English words. Place them across 2-4
  different edge zones; allow at most one vertical cluster. Keep them visibly subordinate to the
  title and aligned with the signature device.
- Infer the dominant color from supplied brand assets or explicit brand information. Otherwise
  choose a category-appropriate dominant color without claiming it is an official brand color.
- Choose the title color from pure white, warm off-white/cream, or near-black only after the
  dominant field and subject lighting are set. Do not default to cream:
  - prefer pure white for cool blue, cyan, violet, black, metallic, icy, technology, automotive,
    performance, and cold-beverage visuals;
  - prefer warm off-white/cream for red, orange, yellow, brown, earth, heritage, craft, food, and
    warm lifestyle visuals;
  - use near-black only when the dominant field is very light and white or cream would lose
    contrast.
  State the selected title color explicitly in the generation prompt.
- Choose the finish texture deliberately:
  - in high-fidelity visual mode, match the reference's grain, haze, bloom, and sharpness;
  - for sports, streetwear, outdoor, youth culture, fashion, and music, prefer subtle fine
    monochromatic grain and optionally a restrained optical haze or highlight halation;
  - for packaging, beverages, automotive, technology, glass, and precision products, keep the hero
    clean and crisp; use only micro-grain in the atmosphere when it improves depth.
  Keep the title, supplied logo, product label, face, and essential material edges sharp. Never use
  grain as a dirty overlay or let haze flatten contrast.
- Never invent sales figures, rankings, awards, certifications, research results, or other factual
  claims.
- For a conceptual product, avoid fake brand marks and dense pseudo-label text. Prefer restrained
  geometric packaging details.
- When a supplied image contains the featured product, describe it as a literal locked asset rather
  than a subject to recreate: preserve every supplied product pixel, silhouette, proportion,
  material, color, control, label, plate, logo, and wordmark. Say “use the supplied product image
  unchanged; no redesign, alternate colorway, fake label, relighting, retouching, or substitute
  product.”
- Keep the visual reference and product reference roles separate: transfer the visual reference's
  art direction to the surrounding scene, but never use it as permission to alter the locked product.
- In locked product-asset mode, describe the product as an immutable supplied layer rather than a
  subject to recreate. Explicitly protect every visible logo, label, material, color, wheel, light,
  and proportion from generative change.
- Quote the exact title. For difficult text, repeat that it must be rendered verbatim.
- Explicitly request a wide 16:9 composition with no border, mockup frame, watermark, or slide
  chrome.

## Generate and finish

1. Call the built-in image-generation tool once by default, with the scene, title, and typography
   generated together. For locked-product work, use the supplied product image literally and
   design only the surrounding visual material. If the user forbids compositing while also requiring
   unchanged product pixels, ask the priority question before calling the tool. For a requested
   paired output, use the completed text version as the master and derive the no-text companion only
   by removing cover typography within recorded text masks.
2. Inspect the completed image for subject relevance, correct reference mode, preserved reference
   cues, composition choice, title fidelity, designed-font legibility, logo policy,
   finish-texture suitability, visible artifacts, and a clearly identifiable signature design
   device.
3. Do not silently retry for content or typography errors.
4. Whenever a product/packaging image was supplied, compare the final product region against that
   source and reject any pixel change in the protected region, including changes to silhouette,
   proportion, material, color, trim, lights, controls, labels, plates, logos, and wordmarks. If
   the requested composition cannot retain the source product unchanged, adjust the surrounding
   composition or ask for permission to switch modes; never repair the product with a generative
   substitute or an overlay after the fact.
5. Copy the generated image into the current workspace unless the user specified another writable
   destination. Never overwrite an existing file; create a versioned sibling.
6. Run:

   ```bash
   python scripts/normalize_cover.py <generated-image> <final-image.png>
   ```

   Resolve `scripts/normalize_cover.py` relative to this skill directory, not the current project.
7. Verify that every final file is a PNG and exactly 1920x1080. For paired output, also verify that
   both versions are identical except for removal of cover typography. Record the exact rectangles
   used for title and perimeter copy, then run:

   ```bash
   python scripts/verify_text_pair.py \
     --text <text-version.png> \
     --no-text <no-text-version.png> \
     --allow-box <x,y,width,height> [--allow-box <x,y,width,height> ...]
   ```

   Do not deliver the pair unless the script confirms pixel identity everywhere outside those text
   rectangles.
8. Render the final image or pair inline and report the saved path(s). Mention a title error or other material
   issue plainly, include official source URLs when web research was used, but wait for the user to
   request another generation.

## Boundaries

- If the request is a general corporate, strategy, data, AI-trends, or annual-report cover with no
  brand/product/marketing purpose, explain that it falls outside this skill.
- If the user requests editable text, a layered source file, or a PPTX, explain that this skill
  returns a flattened PNG, or a matched flattened pair when explicitly requested.
- If the user asks for another version, treat it as a new single generation. Make only the requested
  change while retaining the visual system and exact-title rule.
