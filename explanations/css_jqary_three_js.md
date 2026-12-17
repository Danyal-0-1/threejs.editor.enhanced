# Why Strata borrows CSS selectors and jQuery chaining

**Three.js provides the 3D scene and renderer. Strata adds a compact way to select parts of that scene and edit them.** The small language for those edits is 3DOM, a **domain-specific language** (DSL) for 3D scene editing.

```js
$S('.wheel.front').recolor('#111');
```

Read this as “find all parts tagged as both `wheel` and `front`, then recolor them.” CSS contributes the **selector** syntax. In a webpage, `.wheel.front` selects HTML elements with both classes. jQuery contributes the **select a collection, then call methods on it** pattern. Strata applies that pattern to a tree of Three.js `Object3D` nodes. A car group can contain wheel groups, and those groups can contain meshes with materials. [jQuery collections](https://api.jquery.com/jQuery/) · [Strata language guide](../guides/LANGUAGE.md#selector-grammar)

## Why use `$S()` when Three.js already has a scene graph?

Strata **uses the Three.js scene graph to find the parts**. It adds a query language and reusable editing behavior on top. Three.js already has `getObjectByName()` for the first match, `getObjectsByProperty()` for all matches on one property, and `traverse()` for custom searches. You can build the same edit directly with those tools. `$S()` lets you write the selection and the operation while the editor handles the traversal and edit bookkeeping. [Three.js `Object3D` reference](https://threejs.org/docs/pages/Object3D.html)

| Task | What Strata adds |
| --- | --- |
| Find matching parts | `.wheel.front` combines two class tests. The selector grammar uses `>` for direct children and a space for descendants at any depth. |
| Inspect or navigate the selection | `.count()` checks how many parts matched. `.parent()`, `.children()`, and `.closest(selector)` follow scene-graph relationships. |
| Edit a collection | `.recolor('#111')` applies one edit to the matching parts. For this edit, an empty selection warns and leaves the scene alone. Methods can be chained, for example `.recolor('#111').scale(1.2)`. |
| Isolate a material edit and undo it | Recoloring can clone a shared material so changing the front wheels does not also change the rear wheels. Strata records the recolor commands in its undo history. |

Classes can come from derived scene properties, labels, or custom tags. `listSelectors()` shows what is addressable in the current scene. The live matcher in this checkout skips the leading compound in hierarchy queries such as `.chassis>.wheel.front`. The research parser records both ends of the child relationship. Use `.wheel.front` for the live example. [Live matcher](../docs/editor/js/intelligence/selectorEngine.js#L229) · [Class lookup](../docs/editor/js/intelligence/classDerive.js#L199) · [Shell examples](../guides/LANGUAGE.md)

## What happens when you run the wheel edit?

1. **3DOM selects the parts.** The shell’s `$S()` creates a chainable collection. The selector engine interprets `.wheel.front` as an AND and checks the scene nodes for both classes. [Query and chain implementation](../docs/editor/js/intelligence/opPrimitive.js#L362)
2. **Strata applies the edit and records undo.** `recolorOp()` resolves the targets, parses the color, and expands matched containers to their descendant meshes. It clones shared single materials where needed and groups the commands for one recolor call into one undoable edit. Textured materials get tinted. Meshes with material arrays can be skipped by this recolor path. Each additional edit in a chain can have its own history entry. [Recolor implementation](../docs/editor/js/intelligence/editOps.js#L289) · [Editor history](../docs/editor/js/History.js#L34)
3. **The viewport redraws.** A material-change signal tells the editor to render the updated scene. The viewport calls Three.js with the scene and its active camera. [Material-change listener](../docs/editor/js/Viewport.js#L1093) · [Render call](../docs/editor/js/Viewport.js#L1467)

For a human, the DSL makes “what to edit” and “how to edit it” visible in one line. For an LLM, it gives the prompt a defined set of selectors and verbs to explain. The experiment uses a fixed grammar, so the same tests can parse model outputs consistently. The live editor also has features beyond that research subset. [Research grammar](../grammar_and_3DOM_client/3dom_grammar.w3c.ebnf) · [Live editor operations](../guides/LANGUAGE.md#closed-op-set)

## How the experiment grades the generated program

```text
Editor      $S() text → match scene objects → execute commands → render
Experiment  DSL text → parse into canonical IR → hash → compare with target
```

The **canonical intermediate representation** (IR) describes the requested edits as structured data. Each operation records its verb, arguments, and selector steps. The scorer compares these normalized instructions. Two separate wheel edits can have a different IR from one batch edit even if the rendered result looks identical. [IR schema](../grammar_and_3DOM_client/ir_schema.json) · [Arm B grader](../phase4/code/p4/experiments/armb.py#L159)

In template `t011`, the target is to set metalness to `0.8` on meshes directly inside `.frame` objects directly inside `#panel`. The ordinary selector `#panel>.frame>mesh` and the respelled selector `.panel>#frame>camera` in `d50s3` describe the same target. The experiment parses each with its spelling map. It stores the same selector steps in both cases and reconstructs `raw` as `#panel>.frame>mesh`. It also normalizes equivalent number spellings such as `0.80` and `0.8`, while preserving selector-step and operation order. [Worked example](phase4/research_in_depth/README.md#the-running-example) · [Canonicalizer](../phase4/code/dsl/alien_syntax/src/canonicalize.py)

**SHA-256** turns the UTF-8 bytes of the canonical JSON into a 256-bit fingerprint, normally shown as 64 hexadecimal characters. The grader compares the full digests of the generated and target IRs. For `t011`, the target digest starts with `fcdf05187d6a4e49`. If the model writes the familiar `mesh` instead of `camera` under `d50s3`, the program still parses and the final selector step becomes `group`. The grade is `VALID_WRONG` because the normalized instructions differ. This is a **semantic collision**. [SHA-256 definition](https://csrc.nist.gov/pubs/fips/180-4/upd1/final) · [Hash implementation](../phase4/code/dsl/alien_syntax/src/canonicalize.py#L378) · [Collision classifier](../phase4/code/p4/sites/sites2.py#L130)

## What the LLM study asks and what the paper can claim

Familiar CSS and programming spellings give the study a way to test **pretrained associations**. The ablation reassigns those spellings while keeping the intended edits fixed. When a familiar spelling is still legal but has the wrong meaning, choosing it is a **reversion**. The experiments measure three things. [Experiment overview](phase4/research_in_depth/README.md#the-research-on-one-page)

- **Where and how often?** Arm A compares the model’s preference for the correct and familiar spellings at an exact decision site. It tests the mapping table against a no-table and a length-matched control. In Phase 3.3, the familiar form still won at **40–56% of designed collision sites** with the table present.
- **How many examples help?** The ladder tests 0, 1, 2, 4, 8, 16, and 32 worked examples. `k*` estimates the first point where the familiar form loses its advantage at a site. A first switch can be temporary, and some sites never switch within the tested range.
- **What does the model actually write?** Arm B lets it write a whole program. It measures whether the output reaches each tracked site, whether it reverts once there, and whether the final program matches the target IR. Phase 3.3 reached **13.5%** of tracked sites and reverted at **19.8% of those reached**. [Phase 3.3 results](phase3_3/heldout_results_explained/00_complete_results.md#2-the-verdicts-in-one-table)

**There is a credible evaluation paper here.** Prior work already shows that models can lean on familiar meanings when code rules change. The strongest result here is **H4**, which predicts *where* this happens. With both checkpoints shown the rule table, the base model’s preference predicted its instruction-tuned counterpart’s preferences on unseen mappings, with **AUROC 0.76–0.96** across 20 model-pair × grammar groups. The paper can lead with that result and the controlled way of measuring it. [Python identifier swaps](https://aclanthology.org/2023.findings-acl.19/) · [PLSemanticsBench](https://proceedings.mlr.press/v306/thimmaiah26a.html) · [H4 results and claims](phase4/writing/phase3_3_09_conclusions_claim_strength_and_venues.md#2-claim-by-claim-how-strong-the-main-attack-the-defence)

The evidence covers one DSL in two grammar forms. The cheapest check for the paper is to compare H4’s with-rule score against the same base model’s no-rule score using saved data. The proposed interaction between prior strength and nearby syntax still needs an independent test. The targeted-repair result (H5) needs a rerun because most targeted cells used the wrong map, and some reported `k*` medians need correction. [Baseline shortlist](phase4/writing/litreture_reveiw_1.md#the-short-list) · [H2 design](phase4/research_in_depth/experiment_theory.md#11-the-interaction-h2-and-why-it-is-not-testable) · [Analysis issues](phase4/research_in_depth/README.md#two-faults-in-the-frozen-analysis-code)
