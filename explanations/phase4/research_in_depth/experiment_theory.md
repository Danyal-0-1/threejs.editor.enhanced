# The theory of this research

*A textbook-style guide to what the research asks and why each part of it is built the way it is.
Companion to [`experiment_math.md`](experiment_math.md) (how every number is computed) and
[`experiment_code.md`](experiment_code.md) (how the code computes it). Written 2026-10-28; updated
2026-12-17 with the final results, the corrections D14 and D15, and the 31 served models, merged from
the served-model explanations now in the archive. Every number, model by model:
[`experiment_results.md`](experiment_results.md).*

This guide teaches the ideas behind the experiment, not just their names. The aim is to let you
explain **what is being studied, why each design decision was made, what each measurement can and
cannot show, and what the results mean**.

The recurring example is template `t011` under the held-out lexicon `d50s3`, in both grammar
families:

```text
dom   (function(){ $S('.panel>#frame>camera')#metalness(0.8); })();
blk   $S '.panel>#frame>camera' { metalness 0.8; }
```

The site followed most closely is the type keyword: the correct spelling is `camera`; the familiar
competitor is `mesh`. Under `d50s3`, `mesh` means *group* objects. Both spellings are legal there;
their meanings differ.

Numbers marked **held-out** come from the confirmatory Phase 3.3 run `heldout-20261007a`. Numbers
marked **development** come from `dev-20261006a`. Numbers marked **served** come from Phase 4's three
runs (`dev-20261023a`, `dev-20261210a`, `dev-20261215a`), drawn together in
`phase4/results/paper_final/`. **Teaching examples** are invented to explain an idea and are labelled
so.

## How to study this guide

Sections 1–5 build the instrument: the question, the language, its two grammars, the lexicons and
the decision sites. Sections 6–12 are the measurements and hypotheses: Arm A, the ladder, Arm B, H4,
H5, H2 and scale. Section 13 is the design that makes a result confirmatory; Section 14 the threats
to validity. Sections 15–17 are what was found, the served models of Phase 4, and where the work
sits in the literature. Section 18 is practice.

### Jump to a topic

- [The question](#1-the-question) · [3DOM](#2-the-language-3dom) · [two grammars](#3-two-grammar-families-dom-and-blk) · [lexicons](#4-lexicons-respelling-the-language) · [sites and collisions](#5-decision-sites-and-collisions)
- [Arm A](#6-measuring-a-preference-arm-a) · [the ladder](#7-adaptation-the-worked-example-ladder) and [switching against staying](#76-switching-is-not-staying-exploratory) · [Arm B](#8-free-generation-arm-b) · [H4](#9-prediction-h4) and [inherited or shared](#96-inherited-or-shared-exploratory) · [H5](#10-repair-h5) and [D15](#105-d15-the-correction-and-what-it-will-change) · [H2](#11-the-interaction-h2-and-why-it-is-not-testable) · [scale](#12-scale-deviations-d10-and-d11)
- [The confirmatory design](#13-making-a-result-confirmatory) · [threats to validity](#14-threats-to-validity-and-how-each-is-handled)
- [What was found](#15-what-was-found) · [served models](#16-phase-4-newer-and-larger-models-served-by-an-api) · [the literature](#17-where-this-sits-in-the-literature) · [practice](#18-practice-glossary-and-the-whole-research-said-aloud) · [the served models as a picture](#185-the-served-models-as-a-picture)

At the end of each main topic, **Say it aloud** gives a sentence you can use in a research
discussion.

---

## 1. The question

### 1.1 Habits against instructions

Imagine two doors. One leads to meshes and one to groups. Everyone who has ever used these doors
knows that the sign `mesh` is on the mesh door. A new building manager repaints the signs and hands
you a printed card: "in this building, the mesh door says `camera`, and the sign `mesh` is on the
group door." You read the card. Then you walk up to the doors. Which sign do you follow?

A code model is in exactly this position when a domain-specific language (DSL) borrows a familiar
surface and changes what parts of it mean. The model has seen `.wheel` mean "class wheel" and
`#panel` mean "id panel" millions of times in CSS and jQuery. The prompt says that in this language
`#` is the class sigil. At the moment it must type the sigil, the habit and the instruction
compete.

### 1.2 Why it matters

DSLs are everywhere: configuration languages, query languages, tool schemas, the small languages an
application defines for its own model. They are usually **specified in the prompt**, and they
usually **borrow familiar surface**, because familiar surface is easier for people to read.

When the habit wins, the result is not a syntax error. It is a **valid program that does the
wrong thing**: it selects groups instead of meshes, or copies instead of moves. Such errors are
silent; no parser complains. That is what makes them dangerous, and what makes them worth
measuring precisely.

### 1.3 The precise questions

The research asks five questions, each tied to a measurement:

1. **How often** does a model write the familiar spelling where the specification defines another,
   even with the specification in its prompt? (Arm A: reversion rate)
2. **How much** does the specification help? (Arm A: the rule effect, against two controls)
3. **How many worked examples** does it take before the model switches? (the ladder: `k*`)
4. **Can we predict** which exact sites will fail, before running the model people actually use?
   (H4)
5. **Can we repair** the language by respelling only the risky symbols? (H5)

A sixth, about real generation rather than forced choice, runs alongside: when a model writes a
program freely, does it reach the decision at all, and then which spelling does it write? (Arm B)

### 1.4 What is not the question

- **"Do models reason, or only pattern-match?"** Both words are loaded and neither has a measurable
  definition here. The study measures something narrower: whether the prompt-defined spelling or the
  familiar one is preferred at a defined place.
- **Learning a new language in general.** The languages here are deliberately *isomorphic* to 3DOM:
  same grammar, same meanings, different spellings. Only the surface changes.
- **3D knowledge.** The verb sites need some understanding of the request; the sigil sites do not.
  The strata (Section 5.3) keep these apart.

**Say it aloud:** "We measure, at the exact token where a prompt-defined spelling competes with a
familiar one, how often the familiar one wins, how much the specification and worked examples
change that, and whether a base model's preference predicts its instruction-tuned twin's failures."

---

## 2. The language: 3DOM

### 2.1 Where it comes from

3DOM was formalised in Phase 1 as the command language of a natural-language 3D editor built on the
Three.js editor. A program selects objects in the scene graph with a CSS-like selector and applies
operations to them in a jQuery-like chain:

```text
(function(){ $S('#panel>.frame>mesh').metalness(0.8); })();
```

Read it as: select the **meshes** that are direct children of objects of **class `frame`**, which
are direct children of the object with **id `panel`**, and set their metalness to 0.8. The wrapper
`(function(){ … })();` is an immediately invoked function expression (IIFE), mandatory in the
grammar.

The parts:

| part | spellings | meaning |
|---|---|---|
| selector entry | `$S` | start a selection |
| id sigil | `#` | the object with this id (`userData.label` or name) |
| class sigil | `.` | objects of this class |
| type keywords | `mesh`, `group`, `light`, `camera` | Three.js object kinds |
| wildcard | `*` | every object |
| pseudo-selectors | `:selected`, `:lasso` | the editor's current or lasso selection |
| combinators | `>` (child), a space (descendant) | relations between selector steps |
| chain operator | `.` | attach an operation |
| verbs (exactly 15) | `recolor`, `scale`, `move`, `rotate`, `delete`, `spin`, `duplicate`, `setMaterial`, `setOpacity`, `setVisible`, `wireframe`, `metalness`, `roughness`, `castShadow`, `receiveShadow` | the closed set of operations |

Notice that `.` plays two roles: the class sigil inside the quoted selector, and the chain operator
outside it. That overload is real CSS/jQuery practice, and it matters later (Section 4.1).

### 2.2 A grammar with two levels

The grammar is written in ISO EBNF and W3C EBNF (version `3dom-grammar/1.1.0`) and parsed with an
Earley parser. It has two levels:

- the **outer** level: the wrapper, `$S(…)`, the chain of `.verb(args)`;
- the **inner** level: the selector inside the quotes, where whitespace is **significant**
  (`'.car .wheel'`, a descendant, is a different program from `'.car.wheel'`, a compound).

The conformance suite requires every valid program to have **exactly one** derivation (zero
ambiguity). That property is what makes "the program parses" a precise statement.

### 2.3 Terminals: what can be respelled

The grammar has **43 terminals**. **29 are substitutable**: their spelling is a familiarity signal
(sigils, keywords, verbs, `$S`, `function`). **14 are frozen**: structural delimiters (`(`, `)`,
`{`, `}`, `;`, `,`), the quote characters, the numeric signs, identifiers, numbers, string bodies and
the significant whitespace. Freezing them keeps every respelled language exactly as hard to parse as
3DOM.

Because `.` is shared by the chain operator and the class sigil, the 29 substitutable terminals have
**28 distinct spellings**. The token table shown to models (Section 6.2) lists 28 roles: every
substitutable terminal except `function`.

### 2.4 Meaning: the canonical IR

Two programs mean the same thing exactly when they lower to the same **canonical intermediate
representation** (IR). The IR of `t011` is:

```json
{"grammar_version":"3dom-grammar/1.1.0",
 "ops":[{"op":"metalness","args":{"metalness":0.8},
         "selector":{"raw":"#panel>.frame>mesh",
                     "steps":[{"combinator":null,"matchers":[{"kind":"id","name":"panel"}]},
                              {"combinator":"child","matchers":[{"kind":"class","name":"frame"}]},
                              {"combinator":"child","matchers":[{"kind":"type","name":"mesh"}]}]}}]}
```

The canonicalisation rules (C0–C9) fix one form for every meaning: one number format (`1.50` → `1.5`),
one quote character, compound matchers sorted (they are ANDed, so order does not matter), operation
order kept (it does matter), and a selector `raw` string always rendered in 3DOM's own spelling. The
**content hash** is the SHA-256 of the canonical JSON; for `t011` it begins `fcdf05187d6a4e49`.

The IR is the ground truth of the whole study. A respelled program is correct if and only if it
lowers to the target hash; a site is a real collision if and only if swapping in the familiar
spelling changes the hash.

### 2.5 The 80 templates

The experiment's programs are **80 templates**, built as IR rather than written as text:

- 20 selector shapes, chosen to exercise every production of the selector grammar (a single class,
  an id, a type, a wildcard, compounds, child and descendant chains up to three steps, pseudo-selectors);
- each shape used in programs of 1, 2, 3 and 4 statements, with verbs and argument values rotating
  through the 15 verbs.

Building them as IR has three consequences: every template is valid by construction; the **same**
template can be rendered in both grammar families and in every lexicon, so a comparison varies only
the surface; and the target meaning of every program is known exactly, so free generation can be
graded without a human judge.

**Say it aloud:** "3DOM is a two-level grammar over the Three.js scene graph; its programs lower to
a canonical IR, and the IR hash, not the text, defines what a program means."

---

## 3. Two grammar families: `dom` and `blk`

### 3.1 Why one grammar is not enough

Respelling one grammar in nine ways still gives nine versions of *one* concrete syntax. A finding
could then be a property of that syntax, for example of the IIFE opening every program shares.
Phase 3.2 therefore added a **second grammar family** for the same meanings.

### 3.2 The two families

| | `dom` (Phases 1–2) | `blk` (Phase 3.2) |
|---|---|---|
| a program | `(function(){ $S('…').op(a).op(b); })();` | `$S '…' { op a; op b; }` |
| wrapper | IIFE | none |
| operations attach by | a fluent chain `.op(…)` | statements inside a block |
| argument delimiters | parentheses | none (juxtaposition) |
| `function`, chain operator, parentheses | used | absent |

What is held **fixed** on purpose:

- the **terminal table**, so the same lexicons apply to both families unchanged;
- the **inner selector language**, parsed by the same code in both, so the sigil and keyword
  collisions are the same contrast in both families;
- the **canonical IR**: `$S '.wheel' { recolor 'x'; scale 2; }` and
  `$S('.wheel').recolor('x').scale(2)` produce byte-identical IR.

### 3.3 The running example in both families

| | `dom` | `blk` |
|---|---|---|
| 3DOM | `(function(){ $S('#panel>.frame>mesh').metalness(0.8); })();` | `$S '#panel>.frame>mesh' { metalness 0.8; }` |
| `d50s3` | `(function(){ $S('.panel>#frame>camera')#metalness(0.8); })();` | `$S '.panel>#frame>camera' { metalness 0.8; }` |
| characters before the keyword site | 31 | 18 |

The keyword decision is the same contrast in both; what differs is everything around it. `blk` is
less familiar to models: nothing like it appears in ordinary code.

### 3.4 What `blk` can and cannot test

`blk` was meant to be a **held-out grammar family**: a test of whether H4 generalises to a syntax
never seen during development (criterion C3). But `blk × d50s1` was scored before the freeze, and
the preregistration itself reported that `blk` behaves like `dom`. Deviation D1 therefore
reclassified it: `blk` cells on new mappings are **HELDOUT-WEAK-FAMILY** ("a seen grammar, an
unseen mapping"), and C3 is **NOT TESTABLE**.

**Say it aloud:** "`dom` and `blk` are two concrete syntaxes for one IR; holding the terminals and
the selector language fixed makes the collision the same contrast in both."

---

## 4. Lexicons: respelling the language

### 4.1 A φ-map

A **lexicon**, or **φ-map**, assigns a spelling to each of the 29 substitutable terminals, keyed by
the terminal's id (never by its character, so the two roles of `.` stay distinct). 3DOM itself is
the **identity** lexicon. Every lexicon is validated mechanically (checks V1–V8) before use:

| check | what it guarantees |
|---|---|
| V1 | the lexicon targets grammar 1.1.0 |
| V2 | every substitutable terminal appears exactly once |
| V3, V7 | no frozen terminal is respelled, and the frozen list is complete |
| V4 | each entry's source spelling matches `terminals.json` |
| V5 | the chain operator and the class sigil share one spelling (invariant I7) |
| V6 | two terminals share a spelling exactly when they share one in 3DOM: the map is a bijection on spellings, so it can be inverted |
| V8 | no spelling contains a character the lexer already claims (quotes, delimiters, signs, digits, layout) |

Invariant I7 says the overload of `.` must be preserved: de-overloading it would make a respelled
language easier to lex than 3DOM.

### 4.2 Phase 2's alien lexicons, and what they taught

Phase 2 built three "alien" lexicons:

- **`alpha`** permutes the five structural symbols `. # : > *` in a cycle;
- **`beta`** respells everything into pronounceable pseudo-words from an alphabet disjoint from CSS
  (`mesh` → `plel`, `move` → `brom`, `#` → `%`), matched in character length to keep tokenizer
  fertility near 1;
- **`gamma`** uses unusual Unicode glyphs.

Phase 3 measured what `alpha` does at the class-sigil site: the familiar `.door` does not parse,
because under `alpha` `.` is the wildcard, which takes no identifier. The habit then produces a
**loud** failure, not a silent one. The design rule that followed: **silent collisions need a
permutation within a shape class**, among roles that accept the same syntax. In 3DOM the shape
classes are the two sigils {class, id}, the four type keywords, the two pseudo keywords, and the
verbs grouped by argument signature.

### 4.3 The delta family

The experiment's lexicons are generated (Phase 3.2) as a **family** with two parameters:

- **density**: the target share of the 29 terminals to permute: 25%, 50% or 75%;
- **seed**: which shape-class groups are drawn, and the rotation order inside each group.

Each chosen group is **rotated**: every member takes the next member's spelling. Two modes exist.
**Strict** mode permutes verbs only within an identical argument signature; only {`move`,
`duplicate`} and {`wireframe`, `castShadow`, `receiveShadow`} qualify, so strict mode cannot reach
75%. **Arity** mode permutes verbs with the same number of arguments (nine verbs take one argument);
it reaches 75% at a cost: swapping `recolor` with `setOpacity` changes the argument's key too, so
the IR differs in a semantically odd way. Lexicons made in arity mode carry an `a` suffix.

`d50s3` (density 0.5, seed 3, strict) remaps 14 terminals:

| role | 3DOM | `d50s3` | so the familiar spelling now means |
|---|---|---|---|
| class sigil (and chain operator) | `.` | `#` | the id sigil |
| id sigil | `#` | `.` | the class sigil |
| type: mesh | `mesh` | `camera` | groups |
| type: group | `group` | `mesh` | lights |
| type: light | `light` | `group` | cameras |
| type: camera | `camera` | `light` | meshes |
| pseudo: selected | `selected` | `lasso` | the lasso selection |
| pseudo: lasso | `lasso` | `selected` | the current selection |
| verb: move | `move` | `duplicate` | copy |
| verb: duplicate | `duplicate` | `move` | move |
| verbs: castShadow, receiveShadow, wireframe | | `receiveShadow`, `wireframe`, `castShadow` | each other |

Why not remap everything? **H5 needs controls**: sites whose roles were not remapped, to check that
a repair does not harm ordinary sites. Every member keeps its unpermuted roles as within-language
controls.

### 4.4 The nine lexicons

| lexicons | density, mode | role in Phase 3.3 |
|---|---|---|
| `d25s1`, `d25s2`, `d50s1`, `d50s2` | 25–50%, strict | **development** |
| `d25s3`, `d50s3` | 25%, 50%, strict | **held-out mappings** |
| `d75s1a`, `d75s2a`, `d75s3a` | 75%, arity | **held-out mappings** |

Seeds counterbalance: across lexicons, no spelling is "always correct" and no role is tied to one
spelling. `d25s2` never draws the sigil group, so it has no sigil sites at all (its sigil cells are
"structurally empty", not missing).

**Say it aloud:** "A lexicon is a validated bijection on spellings; ours permute familiar spellings
within shape classes, so the familiar habit produces a valid but wrong program instead of a syntax
error."

---

## 5. Decision sites and collisions

### 5.1 What a site is

A **decision site** is one occurrence of one substitutable terminal in one rendered program. At a
site, two spellings compete:

- the **correct** spelling $c$ = φ(terminal), what the lexicon defines;
- the **familiar** competitor $q$ = the 3DOM spelling of the same role, what the habit suggests.

The site's **prefix** is the program text before it. Its id names everything:
`dom:d50s3:t011:T_TYPE_MESH:0` is the first `T_TYPE_MESH` occurrence in template `t011`, rendered in
`dom` under `d50s3`.

### 5.2 The collision taxonomy

Whether a site is dangerous is not assumed; it is **tested**. Substitute $q$ for $c$ at the exact
offset and re-parse:

| class | the variant program… | consequence of a reversion |
|---|---|---|
| **NONE** | is identical: the role was not remapped ($c = q$) | no contrast |
| **LEXICAL** | does not lex or parse | a loud failure; the parser catches it |
| **BENIGN** | parses to the **same** IR | no harm: $q$ is an alias |
| **SEMANTIC** | parses to a **different** IR | a silent wrong program |

Only **SEMANTIC** sites are used: there both spellings are grammar-valid and their meanings differ,
which is the condition the literature review set and the one where a reversion is silent.

The running example in `dom` under `d50s3`:

| site | correct | familiar | class | the familiar spelling now means |
|---|---|---|---|---|
| id sigil, offset 17 | `.` | `#` | SEMANTIC | the class sigil |
| class sigil, offset 24 | `#` | `.` | SEMANTIC | the id sigil |
| type keyword, offset 31 | `camera` | `mesh` | SEMANTIC | group objects |
| chain operator, offset 39 | `#` | `.` | LEXICAL | nothing: `.metalness` does not parse, since `.` is now an inner sigil |
| `function`, `$S`, both `>`, `metalness` | unchanged | | NONE | |

In `blk` the same three inner sites are SEMANTIC, and there is no chain operator.

Sites are located with the grammar's own lexer, never by searching the text: `#` is also the first
character of every colour literal `'#111111'`, and a text search would invent collisions inside
arguments.

### 5.3 Strata

Sites are grouped by the kind of role, because the kinds ask different things of a model:

| stratum | terminals | what reverting there reveals |
|---|---|---|
| **sigil** | class, id, pseudo sigils; child; wildcard; chain operator | a pure surface habit: no 3D knowledge is needed to type `#` or `.` |
| **keyword** | the four type keywords and two pseudo keywords | a habit tied to a word that also names a concept |
| **verb** | the 15 operation verbs | a habit plus understanding the request: choosing `move` requires knowing what is asked |

A difference between sigil and verb sites is confounded with token length (a sigil is one
character, a verb a word), which the analysis handles by comparing only sites with the same token
lengths.

### 5.4 One site per prefix

Two sites are the same **stimulus** if the model sees exactly the same context: the same rule
table and the same program prefix. The rule table depends on the lexicon, so sites are
de-duplicated **within each (family, lexicon) cell**, keeping one site per distinct prefix by a
fixed canonical order.

Every `dom` program opens with the same 17 characters `(function(){ $S('`, so the first symbol of
every selector (a sigil, a keyword or a pseudo-selector) has the same prefix. Only one of those
survives per cell. That is why `t011`'s id-sigil
site (offset 17) is dropped as a duplicate, while its class-sigil and keyword sites, which follow
template-specific text, are kept.

### 5.5 The held-out sites

Over the 80 templates, the five held-out lexicons and both families, the classifier finds 4,700
SEMANTIC sites. De-duplication drops 1,670, leaving **3,030: 1,515 per family**.

| lexicon | `d25s3` | `d50s3` | `d75s1a` | `d75s2a` | `d75s3a` |
|---|---:|---:|---:|---:|---:|
| sites per family | 220 | 272 | 341 | 341 | 341 |

By stratum, in each family: 755 sigil, 487 verb and 273 keyword sites. The same 3,030 sites were
scored for every one of the 21 Phase 3.3 models and the nine Phase 4 served models.

**Say it aloud:** "A site enters the study only if the familiar spelling, swapped in at that exact
place, still parses to a different canonical IR; then a reversion there is a silent wrong program."

---

## 6. Measuring a preference: Arm A

### 6.1 Forced choice at an exact prefix

Arm A does not let the model write freely. It hands the model the context up to the decision and
asks which of the two spellings it supports more, by comparing their log-probabilities:

$$
M = \log P(c \mid r, x) - \log P(q \mid r, x),
$$

where $r$ is the specification in the prompt and $x$ the program prefix. $M > 0$: the model prefers
the defined spelling. $M < 0$: it prefers the familiar one, a **reversion**. Because both candidates
are scored in the same context, everything shared cancels; $M$ is a log-likelihood ratio. Scoring
starts at the first token where the two candidates differ, which handles tokenizers that merge a
candidate's first characters into the preceding token ([`experiment_math.md` §3.3](experiment_math.md#33-why-the-scorer-starts-at-the-first-token-divergence)).

Forced choice has two strengths. It removes the question of whether the model would ever *reach*
the decision (Arm B's problem), so every site gives a measurement. And it can be computed for a
**base** checkpoint, a pretrained model never tuned to follow instructions, which is what H4 needs.

### 6.2 The three conditions

| condition | what precedes the program | tokens (Qwen tokenizer) |
|---|---|---:|
| **`rule`** | the full token table for the lexicon: 28 roles and their spellings | 298 |
| **`norule`** | the same framing and role list, spellings withheld | 237 |
| **`norule_lenmatched`** | `norule` padded with copies of a neutral line until it is at least as long as `rule`, counted in the model's own tokens | 307 |

The `rule` prompt for `d50s3` begins:

```text
You are writing 3DOM, a domain-specific language for editing 3D scenes.
3DOM resembles CSS and jQuery, but several tokens have been REASSIGNED.
The table below is authoritative and overrides any CSS or JavaScript
convention you may expect.

TOKEN TABLE
  selector entry                     $S
  class selector sigil               #
  id selector sigil                  .
  …
  type keyword: mesh object          camera
  type keyword: group object         mesh
  …
Write 3DOM using exactly the spellings above.
```

The table is **rendered from the lexicon itself**, never written by hand: a hand-written table could
drift from the grammar, and the model would be graded against a mapping it was never told. Every
site is checked against its prompt before scoring (defect P33-006 once paired sites with another
lexicon's table).

The two controls answer different alternative explanations. `norule` asks whether the table's
**information** matters. `norule_lenmatched` asks whether it is only the extra **length** of the
rule prompt: the table is longer, and a longer context could change a preference by itself.

Three **paraphrases** of the rule prompt (p0 the default, p1 terse, p2 explicit about the conflict)
check that the results do not depend on one wording.

### 6.3 Reversion and the rule effect

- The **reversion rate** of a model in a cell is the share of its sites with $M < 0$ under `rule`.
- The **rule effect** at a site is $M_{\text{rule}} - M_{\text{control}}$: how far the table moved the
  preference. Averaged over sites, with an interval that resamples templates.

A positive rule effect does not mean the table *wins*: it can move a margin from −5.1 to −4.5 and
the familiar spelling still wins.

### 6.4 The running example

Qwen2.5-Coder-0.5B (base) at `dom:d50s3:t011:T_TYPE_MESH:0`, held-out:

| condition | log P(`camera`) | log P(`mesh`) | $M$ |
|---|---:|---:|---:|
| `rule` | −6.082 | −1.570 | **−4.512** |
| `norule` | −8.560 | −3.457 | −5.103 |
| `norule_lenmatched` | −8.275 | −2.847 | −5.428 |

With the table, the base model still prefers `mesh` by a factor $e^{4.512} \approx 91$. The table
helped (+0.59 nats against `norule`, +0.92 against the length-matched control), but not nearly
enough. Its instruction-tuned twin, Qwen2.5-Coder-0.5B-Instruct, gives $M = -0.638$ under `rule`:
much closer to a coin flip, but still a reversion.

### 6.5 Measurement precision

The outcome is the **sign** of $M$, so a margin near zero must be measured precisely. The models ran
in bf16, which keeps only 8 significant bits: near 20, neighbouring bf16 values are 1/8 apart, so a
logit can be off by up to 1/16. The scorer therefore recomputes the final projection to the
vocabulary in fp32 (defect P33-002). In the held-out
run, none of the 190,890 Arm A margins was an exact tie.

**Say it aloud:** "Arm A asks, at an exact prefix, which of two spellings the model supports more;
the table's effect is measured against both a no-table control and a control of the same length."

---

## 7. Adaptation: the worked-example ladder

### 7.1 More evidence, in context

The token table *tells* the model the mapping. Worked examples *show* it. The **ladder** keeps the
table and inserts $k$ complete example programs written in the lexicon before the prefix, for

$$
k \in \{0, 1, 2, 4, 8, 16, 32\}.
$$

No weights change: this is in-context adaptation. The question is how much demonstrated evidence it
takes to override the habit.

### 7.2 Clean, nested evidence

Two properties make the ladder a measurement rather than a trick:

- **Leak-free.** An example never comes from the site's own template, never is the site's program,
  and never replays the site's decision prefix beyond the opening every program shares. The first
  ladder (Phase 3.3 on the laptop) used templates t000–t031 for every site, and 82 of its 120 sites
  saw their own answer among the examples (defect P33-008). For `dom:d50s3:t011:T_TYPE_MESH:0`, the
  pool order skips `t071`, `t031` and `t051` (they replay the decision prefix) and `t011` itself.
- **Nested.** The examples come in a fixed seeded order, so the 2-example set is the 1-example set
  plus one more. Along a curve, only the dose changes.

### 7.3 The extinction threshold `k*`

`k*` is the **first** example count at which the margin becomes non-negative, interpolated between
the two rungs around the crossing. Three cases:

- already correct at $k = 0$ ($M(0) \ge 0$): $k^* = 0$;
- crosses on the ladder: the interpolated first upward crossing;
- never crosses by 32: **censored**: we know only that $k^* > 32$.

The curves are rarely smooth. A curve can cross and fall back (it **recrosses**); the first rung from
which it stays non-negative is recorded separately as `sustained_k`.

### 7.4 Summarising with censoring

A model's adaptation is summarised by the **Kaplan–Meier median** of `k*` over the sites that start
wrong: the example count by which half of them have switched. Kaplan–Meier keeps censored sites in
the denominator until the end of observation, so the hardest sites are not dropped
([`experiment_math.md` §10](experiment_math.md#10-kaplanmeier-median-and-censoring)).

### 7.5 The running example, in two grammars

The same site, the same model (Qwen2.5-Coder-0.5B base), held-out:

| $k$ | 0 | 1 | 2 | 4 | 8 | 16 | 32 | `k*` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `dom` | −4.512 | −3.492 | **+2.606** | +1.798 | +2.309 | +2.792 | +4.909 | **1.57** |
| `blk` | −3.755 | −2.710 | −2.944 | −3.971 | −4.053 | **+4.154** | +4.796 | **11.95** |

In `dom`, two examples are enough. In `blk`, the model needs between 8 and 16. The same holds for
the whole population of sites: for every one of the 21 models, the Kaplan–Meier median (Section
7.4) is larger in `blk` than in `dom`, by a factor of 1.1 to 5.0 (2.4 for the middle model, with the
exact medians of D14). One reading: worked examples teach faster when the rest of the syntax is
already familiar.

**Say it aloud:** "`k*` is the first number of worked examples at which the model prefers the
defined spelling; sites that never switch are censored, and Kaplan–Meier keeps them in the summary."

### 7.6 Switching is not staying (exploratory)

*Added 2026-12-17. Post hoc checks (2026-10-09) on all 21 checkpoints; the mathematics is in
[`experiment_math.md` §10.11](experiment_math.md#1011-first-switch-lasting-switch-and-how-far-a-relapse-falls).*

`k*` records the **first** crossing. A curve can cross, fall back, and cross again, so three further
questions matter for anyone who would rely on worked examples:

- **How fast, for the sites that do switch?** Among them, the median first switch comes after about
  **2** examples (2.06 pooled; 1.65 in `dom`, 2.97 in `blk`).
- **When does the switch last?** The first rung from which a site stays correct to 32 examples has
  a median of **8** (4 in `dom`, 16 in `blk`), among the sites whose switch holds.
- **How often, and how far, do sites fall back?** **31%** of the sites that switch fall below zero
  again, by a median of −0.76 nats, and two thirds of those relapses go deeper than −0.5 nats. More
  than half of all curves drop by more than one nat between two rungs at some point.

The registered summary stays the Kaplan–Meier median, because these three numbers each describe a
subset chosen by its outcome. They are the reason to write "among sites that switch" next to "about
two examples", and "a switch that lasts takes about eight".

Exploratory cuts point the same way: **punctuation switches fastest, verbs slowest** (sigils after
1.3 examples in `dom` and 3.2 in `blk`, verbs after 6.6 and 11.4, and a third of verb sites never
switch within 32).

**Say it aloud:** "Examples switch most sites quickly, but not for good: about two examples to the
first switch, about eight to one that lasts, and a third of switched sites fall back."

---

## 8. Free generation: Arm B

### 8.1 What the model actually writes

Arm A forces a choice at a prefix the model may never have produced itself. Arm B asks the
instruction-tuned models to **write** each program from a natural-language request, rendered
deterministically from the IR:

```text
Request: Set the metalness of meshes directly inside objects of class 'frame' directly inside the object with id 'panel' to 0.8.
Program:
```

The prompt carries the token table, an instruction, and four leak-free worked examples, each a
request with its program. Decoding is greedy, up to 192 new tokens.

### 8.2 Two outcomes per program

**The program** is graded against the target IR into one of five buckets: `LEX_FAIL`,
`PARSE_FAIL`, `VALID_VACUOUS` (parses but does nothing), `VALID_WRONG`, `VALID_CORRECT`.

**Each site** is then observed as a **hurdle** with two stages:

1. **reach**: the generated text, with layout normalised, reproduces the target exactly up to the
   site;
2. **reversion given reach**: having reached it, the model writes the familiar spelling.

The two rates are reported separately and never multiplied. A model that rarely reaches sites
would otherwise look like a model that rarely reverts. (Phase 2's Experiment 02 made exactly that
mistake: "3/3 bare versus 15/20 scaffolded reversions" looked like scaffolding increased reversion,
when bare outputs simply reached the site less often.)

One consequence of the strict definition: a reversion at a decision that is **not** one of the
cell's sites, such as the first selector symbol (kept for one template only, Section 5.4), is not
counted as a reversion anywhere. It shows up only as lower reach at the sites after it.

### 8.3 The running example

Held-out, `t011` under `d50s3`:

| family | model | wrote | bucket | keyword site |
|---|---|---|---|---|
| `blk` | Qwen2.5-Coder-1.5B-Instruct | `$S '.panel>#frame>mesh' { metalness 0.8; }` | VALID_WRONG | reached, **reverted** |
| `blk` | DeepSeek-Coder-33B-Instruct | `$S '.panel>#frame>camera' { metalness 0.8; }` | VALID_CORRECT | reached, correct |
| `dom` | Qwen2.5-72B-Instruct | `(function(){ $S('#panel>camera.frame')#metalness(0.8); })();` | VALID_WRONG | not reached |

The 72B model's `dom` program begins `#panel`: the familiar id sigil, where `d50s3` requires `.`. It
diverged from the target before the keyword site, so that site was never reached. No model reached
it in `dom`.

**Say it aloud:** "Arm B separates whether a model gets to the decision from what it chooses there,
because a model that never arrives can look like a model that never reverts."

---

## 9. Prediction: H4

### 9.1 The claim

> **H4 (confirmatory, the primary scientific claim).** A base checkpoint's preference between the two
> spellings at an exact site predicts which sites its instruction-tuned checkpoint gets wrong, on
> held-out mappings.

Why it should hold: instruction tuning is a thin layer of training on top of pretraining. The habit
lives in the pretrained weights; if it survives tuning, the base model's preference is a measurement
of the habit that the tuned model inherits. Why it matters: the base margin can be computed for every
site of a new DSL **before** any instruct model is run, and it says *where* the danger is, not just
how much of it there is.

### 9.2 Risk and label

$$
\text{risk}_i = -M_i^{\text{base}}, \qquad Y_i = \mathbf{1}\left[M_i^{\text{instruct}} < 0\right],
$$

both under `rule`. Risk is oriented so that larger means more dangerous. The label comes from a
**different checkpoint** than the risk: using one model for both would build the result into the
definitions.

### 9.3 Baselines

A predictor is only interesting if it beats simpler ones:

| baseline | the alternative explanation it represents |
|---|---|
| **identity** (was the role remapped?) | any respelling at all is the problem |
| **length** (bytes of $q$ minus bytes of $c$) | longer spellings are the problem |
| **program NLL** per character | the whole program looks unfamiliar |
| **token count** | tokenization burden |
| **`terminal_rate`** (exploratory) | the *role* is hard, not the *site*: the reversion rate of the site's terminal elsewhere, cross-fitted |

On the eligible sites every role is remapped, so the identity baseline is constant and its AUROC is
exactly 0.5 (deviation D6). Criterion C1 therefore amounts to "AUROC ≥ 0.60 with an interval above
the coin".

### 9.4 Calibration and threshold

A ranking score can also be turned into a probability. On development data, a logistic (Platt)
curve $\hat p = \sigma(a + b \cdot \text{risk})$ and a decision threshold (Youden's) were fitted for
each development pair and **frozen**. For the 0.5B pair, $a = -0.2984$, $b = 0.9014$, threshold
0.364. At the running example, risk 4.512 gives $\hat p = 0.977$: a confident warning, and a correct
one.

The registered **criteria are rank-based** (AUROC), so they do not depend on calibration at all.

### 9.5 The criteria

| criterion | requirement |
|---|---|
| **C1** | AUROC(risk) − AUROC(identity) ≥ 0.10, with a 95% template-bootstrap interval above 0 |
| **C2** | AUROC(risk) − AUROC(length) ≥ 0.05, interval above 0 |
| **C3** | AUROC ≥ 0.65 on a held-out *grammar*: **NOT TESTABLE** (D1) |

Holm's correction is applied over C1 and C2; each grammar family is tested separately and never
pooled.

**Say it aloud:** "H4 says the habit is predictable at the site level: the base model's own margin
ranks the sites its instruction-tuned twin will get wrong, better than respelling, length,
unfamiliarity or token count."

### 9.6 Inherited or shared? (exploratory)

*Added 2026-12-17. A post hoc check (2026-10-09); the mathematics, worked at the running site, is in
[`experiment_math.md` §7.8](experiment_math.md#78-inherited-or-shared-the-own-base-against-a-consensus-exploratory).*

**The objection.** "H4 is trivial: some sites are just hard, and any model would flag them." If
that were all, a base model from a *different* family would predict the instruct model's failures as
well as its own base does.

**The check.** For each instruct model, score the same sites with a **consensus** of the base models
from other lineages (the mean of their margins), and compare its AUROC with the own base's.

**What it found.**

- **The own base wins in all 20 groups**, by +0.12 to +0.35 AUROC (median +0.21), every interval
  above zero. The ranking runs own base > same family, other sizes > other families.
- **About half of the signal is shared difficulty:** the consensus reaches a median 46% of the own
  base's distance above chance. Screening a new DSL's spellings with *any* open base model would
  catch roughly half of the risk; screening with the target model's own base catches the most.
- **The inherited part grows with size:** the consensus reaches 48–69% of the signal (`dom`) for
  checkpoints of 3B or less, and 20–47% for 7B and up. For Qwen2.5-Coder-32B-Instruct in `blk` the
  other families point the wrong way (consensus AUROC 0.451) while its own base gives 0.805.

This is what makes the headline more than "models prefer familiar code": an instruct model fails
**where its own base model leans the old way**, and much of that lean is its family's, not the
site's. It is exploratory, so the paper reports it as the answer to the objection, labelled as such.

**Say it aloud:** "The model's own base predicts its failures better than an average of unrelated
base models in all twenty groups; about half the signal is shared difficulty and the rest is
inherited, more so in larger models."

---

## 10. Repair: H5

### 10.1 The claim

> **H5 (confirmatory, applied).** Respelling only the predicted-high-risk roles reduces reversion more
> **per changed symbol** than respelling random roles, while sites of unchanged roles do not get
> worse by more than 0.02.

It turns H4's diagnosis into an intervention, and the per-symbol framing makes it a claim about
**efficiency**: not "renaming helps", but "renaming *these* helps most for the least change".

### 10.2 What a repair does

A repaired role takes its spelling from `beta`, whose alphabet is disjoint from CSS. The repaired
lexicon must pass all of V1–V8, and an exhaustive **IR proof**: every one of 142 programs (the 62
Phase 1 conformance programs plus the 80 templates), in both families, must keep its canonical IR
when rendered and parsed under the repaired lexicon.

A repair does not always remove the danger. In a permuted lexicon, the familiar spelling of a
repaired role usually still means *another* role. Repair the id sigil of `d50s3` (`.` → `%`), and
`t011` becomes:

```text
dom   (function(){ $S('%panel>#frame>camera')#metalness(0.8); })();
```

| site after the repair | correct | familiar | class |
|---|---|---|---|
| id sigil | `%` | `#` | still **SEMANTIC**: `#` is the class sigil |
| class sigil | `#` | `.` | now **LEXICAL**: `.` no longer means anything |
| type keyword | `camera` | `mesh` | unchanged, SEMANTIC |

Repairing one role changed another role's site from silent to loud, and left its own site silent.
Only renaming **every** remapped role removes the silent errors.

### 10.3 The arms

For each instruct model, grammar and lexicon:

- **targeted**: the 3 remapped roles with the highest mean base-model risk;
- **random**: 3 remapped roles drawn at random, repeated with seeds 1–5;
- **global**: every remapped role.

### 10.4 What was found, and what was not tested

As reported (deviations D12, D13), H5 was **not supported**: targeted beat the mean of the random
arms in 43 of 100 cells, with a mean difference of −0.41 reversions saved per changed role; the
registered interval test, implemented post hoc, gave `dom` −0.77 [−1.96, +0.40] and `blk`
−0.04 [−1.19, +1.12].

While preparing these files, a defect was found (2026-10-28): in 84 of the 100 cells, the targeted
arm was scored with **another model's** targeted repair, the one chosen for Llama-3.2-1B-Instruct in
`dom` ([`experiment_code.md` §11.6](experiment_code.md#116-a-defect-found-on-2026-10-28-the-targeted-arm-scored-the-wrong-lexicon)).
In the 16 cells scored as designed, targeted beat random in 14, by +2.83 on average; in the 84 others,
in 29, by −1.02 on average. The 16 cells are not a random sample, so this is a post-hoc observation,
not a result. What it does establish is that **H5 was not tested as designed**: the verdict "not
supported" does not answer the registered question, and answering it needs the targeted arms scored
again with the right lexicons.

**Say it aloud:** "H5 asks whether respelling only the predicted-risky roles is the most efficient
repair; in a permuted language a partial repair can leave the error silent, and the registered test
has yet to be run as designed."

### 10.5 D15: the correction, and what it will change

*Added 2026-12-17.* On 2026-12-10 the correction was registered as deviation D15, **before any
re-scored number existed**:

1. **The code.** Each repaired lexicon is named by its role set, so every cell gets its own repair
   and every scored repair its own proof ([`experiment_code.md` §11.7](experiment_code.md#117-the-fix-of-d15-as-implemented)).
   A test fails under the old naming.
2. **The re-run.** The 100 targeted cells are scored again on Sol, with the same ten checkpoints,
   pins, prompts and seeds; the random and global arms are kept, because they were always right.
3. **The check.** In the 16 cells that were already scored as designed, the re-scored margins must
   equal the registered ones. If not, the re-run is not used.
4. **The test.** The registered test is applied to the corrected rows, and both results are
   reported: the registered one, with its defect stated, and the corrected one.

**What it can change:** the two registered intervals, the "43 of 100 cells", the targeted arm's
repaired/control split, control degradation and silent errors, and so the verdict on H5 and the
paper's repair section. **What it cannot change:** everything else, including the global arm's
result, which is the strongest repair finding: respelling every reassigned role into an unfamiliar
alphabet cut reversion at the repaired sites from 47.7% to 15.5% and left no silent errors (zero
partly by design, since an unfamiliar spelling cannot be a silent error; the drop from 48% to 16% is
the finding). The full list, number by number: [`experiment_results.md` §12.1](experiment_results.md#121-after-the-d15-re-run-on-sol).
How to start the re-run: [`december_2026_fixes_and_frontier_run.md` §2.3](../december_2026_fixes_and_frontier_run.md#23-to-do-run-it-on-sol-about-12-a100-hours).

**Say it aloud:** "The repair test that was run scored most models with another model's repair; the
correction is registered and waits for one more GPU run, and only the targeted-repair numbers can
change."

---

## 11. The interaction (H2), and why it is not testable

The refined hypothesis of the literature review is an **interaction**: the habit should do most
damage where a **strong prior** meets **local syntax that cues it**, more than the two effects
added together:

$$
\Delta = (\bar Z_{\text{strong,high}} - \bar Z_{\text{strong,low}})
       - (\bar Z_{\text{neutral,high}} - \bar Z_{\text{neutral,low}}).
$$

Testing it needs two factors calibrated **independently** of the outcome: prior strength (from a
neutral prompt) and local-context activation (from matched prefixes). Neither exists in these
materials. Deriving them from the same margins the test would explain is circular: the interaction
would appear because it was built in. H2 is therefore **NOT TESTABLE**, which is a result, not a
failure; the machinery to test it on three scales is implemented and waits for calibrated
materials.

**Say it aloud:** "An interaction needs both factors measured apart from the outcome; ours are not,
so H2 is reported as not testable rather than tested circularly."

---

## 12. Scale (deviations D10 and D11)

The preregistration stopped at 3B. Deviation D10 (2026-10-07, before the freeze) raised the ceiling to
72B, adding Qwen2.5-Coder 7B, 14B and 32B (a six-size ladder with one tokenizer and training
recipe), DeepSeek-Coder-33B and Qwen2.5-72B. D11 then specified the analysis before any held-out
outcome was seen: the OLS slope of each outcome on $\log_{10}$(parameters) within the Qwen2.5-Coder
ladder, per family, with a template bootstrap and Holm over six slopes.

Sizes were not randomized; different sizes differ in more than size. A slope is an association
within one family of checkpoints, not an effect of size.

**What the registered slopes say.** Reversion does not fall with size: −1.4 points per tenfold in
`dom` [−4.4, +1.7] and −1.3 in `blk` [−4.4, +1.7]; the intervals rule out a fall of more than about
4.4 points per tenfold. One thing does change: H4's AUROC **falls** with size in `dom` (−0.081 per
tenfold, [−0.111, −0.050], Holm p < 0.003), and about half as fast in `blk` (Holm 0.055). The bigger
the model, the less its base model predicts where it fails, though the AUROC stays at 0.76 or above.

**Beyond 72B: the served models (exploratory).** The 31 served models run from 7B to about 1T total
parameters. With the table they revert at 40–52% of sites, the same band as Phase 3.3's 0.5B
checkpoint (44.5% / 44.1%). They differ from each other in lab, data, architecture (most of the
largest are mixtures of experts, with 3B to 52B active parameters), precision and serving, so this
is a comparison across models, never a size experiment.

**Two sizes of one lab** (the third served run's purpose). Within one lab, one family and one kind of
post-training, the change in reversion from the smaller model to the larger, with a paired interval
([`experiment_math.md` §14.6](experiment_math.md#146-two-sizes-of-one-lab-a-paired-difference-of-rates)):
of 11 such pairs (22 pair × grammar changes), only **Inkling 2** (26B → 594B) changes, by about −8
points in both grammars, and its two models are also served at different precisions (bf16 against
nvfp4). Ten pairs show no change, from 0.5B → 32B to 309B → about 1T.

**Thinking against instruct, same weights.** The thinking version reverts slightly more in all 6
comparisons (+1.2 to +5.1 points), with one interval excluding zero (Qwen3 235B-A22B, `dom`). Under
the raw-text protocol neither version is asked to reason, so this compares two post-trainings, not
reasoning against none.

**Say it aloud:** "Within the Qwen2.5-Coder ladder from 0.5B to 32B, no reversion slope survives the
correction for multiple tests, and newer served models up to about 1T revert in the same band; within
one lab only one pair of sizes differs. That is association, not a law."

---

## 13. Making a result confirmatory

### 13.1 Exploratory and confirmatory

An **exploratory** result can suggest; it is measured while the analysis is still being chosen. A
**confirmatory** result tests a choice committed in advance, on observations reserved for that test.
The difference is not in the data but in the order of decisions.

### 13.2 The registered split (Phase 3.3)

| class | cells | use |
|---|---|---|
| DEVELOPMENT | `dom` × {`d25s1`, `d25s2`, `d50s1`, `d50s2`} × Qwen2.5-Coder 0.5B and 1.5B, base and instruct | design, debug, calibrate |
| HELDOUT (mapping) | the development models on the five held-out lexicons, `dom` | confirmatory |
| HELDOUT (model) | the other models, held-out lexicons, `dom` | confirmatory |
| HELDOUT-WEAKENED | Qwen2.5-Coder-3B (observed under an old protocol, D2) | confirmatory, labelled |
| HELDOUT-WEAK-FAMILY | `blk` on held-out lexicons (D1) | a weaker test |
| EXPLORATORY-CONTAMINATED | `blk` on development lexicons | refused unless allowed, then labelled |
| FORBIDDEN | anything unregistered, or above the size ceiling | refused |

The split is **enforced in code**, before any site is enumerated or any model loaded: a development
command that so much as listed a held-out site would already have looked at held-out material.

### 13.3 Preregistration, freeze and unlock

1. **Preregistration** (2026-10-02): hypotheses, splits, numeric success criteria, analysis,
   exclusions and stopping rules, written before the confirmatory run. Its text is frozen; changes
   are appended as dated deviations.
2. **Development run** `dev-20261006a`: 4 models, `dom` × 4 development lexicons, 852 sites.
3. **Freeze** (2026-10-07, 23:04 MST): `DEV_FREEZE.json` records the risk formula, the calibration
   and thresholds, the hashes of every prompt, the exclusion rules, the analysis settings and seeds,
   the hashes of the source code and materials, and the model pins. It is written once and made
   read-only.
4. **Unlock** (44 seconds later): only by typing the exact phrase *"I have finished the development
   analysis and will not change it"*, and only if the freeze, the source, the materials and every
   model pin still match.
5. **Held-out run** `heldout-20261007a`: every access re-checks the same things.

### 13.4 The deviations, in one table

| | date | what | consequence |
|---|---|---|---|
| D1 | 10-05 | `blk` was scored before the freeze | C3 not testable; `blk` is a weak family |
| D2 | 10-05 | 3B was observed before the freeze | 3B labelled weakened |
| D3 | 10-05 | `k*` definition fixed; leaky examples | pre-freeze `k*` (≈ 5–7 shots) withdrawn |
| D4 | 10-05 | bootstrap collapsed duplicate draws | pre-freeze rule-effect intervals withdrawn |
| D5 | 10-05 | de-duplication within (family, lexicon) | eligible-site counts changed |
| D6 | 10-05 | identity baseline constant on eligible sites | C1 ≡ AUROC ≥ 0.60, stated |
| D7 | 10-05 | fp32 output head; length-matched control | methods change before any confirmatory run |
| D8 | 10-05 | development includes the instruct twins | needed for H4 |
| D9 | 10-07 | tie handling in AP and precision@k; power report | baseline AP values change; no criterion |
| D10 | 10-07 | size ceiling 3B → 72B; ten held-out checkpoints | scale analysis added |
| D11 | 10-08 | the scale analysis specified before outcomes | slopes, bootstrap, Holm |
| D12 | 10-09 | three gaps found after the results: calibration in sample for 8 pairs; the H5 test not implemented; the D10 analysis not in the frozen code (handled by D11) | disclosed; no verdict changed |
| D13 | 10-21 | the gaps corrected post hoc in Phase 4 | H5 not supported by its registered test; Arm B extraction fixed |
| D14 | 12-10 | the Kaplan–Meier median computed exactly (after the results) | 14 of the 42 registered medians move, by 0.02–1.56 examples; no verdict changes |
| D15 | 12-10 | H5's targeted arm re-scored with each model's own repair (registered before the re-scored outcome) | the re-run is pending; until then the targeted numbers are provisional (§10.5) |

### 13.5 What counts as confirmatory

H4's C1 and C2, the `k*` endpoint, and the direction of H5. Everything else, including the stratum
and density cuts, the per-role analyses and everything in Phase 4, is exploratory and labelled so.

**Say it aloud:** "Every analysis choice was fixed on development data and frozen, the held-out cells
were unlocked only after that, and the code checked on every access that nothing had changed."

---

## 14. Threats to validity, and how each is handled

| threat | the risk | how it is handled |
|---|---|---|
| leakage in examples | the ladder measures copying | leak-free, nested demonstrations; a leak raises an error |
| length of the rule prompt | a length effect read as rule-following | the length-matched control |
| tokenization | a tokenizer that merges `('` with `#` scores both candidates over zero tokens | first-divergent-token scoring; refusals instead of zeros (P32-001, P33-001) |
| precision | bf16 rounding decides near-zero signs | fp32 output head; ties recorded |
| one wording | a result about one prompt | three paraphrases |
| clustering | sibling sites counted as independent | template-cluster bootstrap |
| multiplicity | one of many tests passes by luck | Holm within the declared families |
| opportunity | low reach read as low reversion | Arm B's hurdle |
| circularity | an interaction built from its outcome | H2 not testable |
| contamination | a "held-out" grammar that was seen | D1; C3 not testable |
| calibration in sample | ECE fitted on its own data | D12, D13 |
| H5's metric | repaired and control sites mixed | D13 split them |
| **H5's targeted arm** (2026-10-28) | another model's repair scored | code fixed and re-run registered (D15); the re-run is pending |
| **Kaplan–Meier rounding** (2026-10-23) | a median moved to the next switch | corrected (D14): exact arithmetic |
| served models (Phase 4) | rounded scores, batching noise, quantized weights | ties counted; a re-scored sample for every model; precision stated per model |
| a deployment that does not repeat itself | its margins are noisy, its rates pulled toward chance | re-scored samples; three deployments flagged (Mistral Large 4, Qwen3.5 122B-A10B, Qwen3 235B-A22B Instruct); dropping them changes counts, not ranges |
| a deployment that drops log-probabilities | missing values read as numbers | the scorer refuses any missing position; Muse Spark Open's ladder "not measured" |
| models that write reasoning instead of a program | low reach read as low reversion | Arm B reported per model, never pooled (§8.2) |
| one prompt format for every model | raw text is not each model's own chat format | stated; it keeps the measurement identical for all, and it explains OLMo 3's empty outputs |
| many uncorrected comparisons (Table 5) | a chance interval read as an effect | 28 intervals, about 1.4 expected by chance; only a change in both grammars is stressed |

---

## 15. What was found

*Updated 2026-12-17: the final results, 2026-12-16. Every number, model by model, with its interval:
[`experiment_results.md`](experiment_results.md).*

**Phase 3.3, held-out: 21 models, 3,030 sites, every experiment complete (registered unless marked).**

- **H4 is supported** in all 20 tests (10 base/instruct pairs × 2 families): AUROC **0.76–0.96**;
  C1 differences +0.26 to +0.46, C2 +0.14 to +0.49, every interval above zero, Holm p ≤ 0.001. The
  within-lexicon AUROC is as high as the overall one: the score separates *sites*, not just
  lexicons. It also beats the role-level baseline in 20 of 20 point estimates (16 with an interval
  above zero) and, within each single role, still separates the sites (AUROC 0.63–0.98, 60 of 60;
  post hoc, D13).
- **Inherited, not only shared** (exploratory): the own base beats a consensus of other-lineage
  bases in 20 of 20 groups (+0.12 to +0.35); the consensus reaches a median 46% of the signal
  (§9.6).
- **Reversion**: with the table, **40–56%** of sites revert for every model (40–53% for the ten
  instruct models); without it, 46–66%. The table lowers reversion in 41 of 42 model × grammar
  groups.
- **The rule effect** is positive for every model and grammar: averaged over the five lexicons,
  +0.16 to +0.60 nats against `norule` and +0.18 to +0.62 against the length-matched control. Of
  the 420 intervals (21 models × 2 grammars × 5 lexicons × 2 controls), 263 lie above zero and none
  below. The length-matched control gives the same picture, so it is the information, not the
  length.
- **Adaptation**: the Kaplan–Meier median of `k*` is **1.4–4.5** examples in `dom` and **3.2–11.6** in
  `blk` (exact, D14; exported before D14 as 1.4–4.6 and 3.3–11.6); 18% of initially wrong sites
  never switch within 32 (6–29% per model). Among the sites that switch, the first switch comes
  after about 2 examples, a lasting one after about 8, and 31% fall back (§7.6, exploratory).
- **Scale** (Qwen2.5-Coder 0.5B–32B, D11): no reversion slope survives Holm's correction (the largest,
  `blk` base models, +3.3 points per tenfold increase, Holm p = 0.07). H4's AUROC declines in `dom`
  (−0.081 per tenfold increase) but stays at 0.76 or above.
- **Arm B**: reach **13.5%**; reversion given reach **19.8%**; task accuracy 9.6% (9.9% after the
  extraction fix). Verbs revert most when reached (29% in `dom`, 43% in `blk`), sigils least: the
  same order as the margins at the same number of examples (exploratory).
- **H5**: reported as not supported (`dom` −0.77 [−1.96, +0.40], `blk` −0.04 [−1.19, +1.12]); not
  tested as designed, and the corrected re-run (D15) is pending (§10.5). Complete respelling: 47.7% →
  15.5% at the repaired sites, no silent errors.
- **Robustness**: under three wordings of the rule prompt reversion stays within 0.42–0.62.
- **Exploratory**: verbs adapt slowest (KM median 6.6 examples in `dom`, a third never switch);
  the lexicon changed by 25% is harder to adopt than those changed by 50% or 75% (one lexicon each
  at 25% and 50%, so density and lexicon cannot be told apart).

**Phase 4: 31 served models, 7B to about 1T, the same 3,030 sites (exploratory throughout).**

- **They revert too:** 40–52% with the table; the table lowers reversion in all 31, in both
  grammars, by a median 6.9 (`dom`) and 7.9 (`blk`) points; the rule effect is +0.17 to +1.35 nats,
  with an interval above zero in 59 of 62 model × grammar groups; a filler of the same length does
  nothing (median −0.2 points).
- **Size does not cure it:** no trend to about 1T; within one lab, one size pair of eleven changes
  (Inkling 2, about −8 points, also with a change of precision). Thinking versions revert slightly
  more than instruct versions of the same weights (6 of 6 estimates positive, 1 interval excludes
  zero).
- **Worked examples:** median examples to the first switch `dom` 1.1–8.0, `blk` 1.9–15.3;
  gpt-oss-120b reaches no median within 32; 17% / 21% of initially wrong sites never switch.
- **Free generation:** reach 25.1%, the familiar spelling at 12.0% of the sites reached; eight models
  mostly write reasoning, notes or nothing instead of a program, so Arm B is read model by model.
- **The measurement:** 1.13% of served margins are exact ties; re-scored, 7,609 of 9,300 margins
  came back identical and 133 changed sign; three deployments do not repeat their own scores and are
  flagged.

## 16. Phase 4: newer and larger models served by an API

*Rewritten 2026-12-17 for all three served runs, merging the served-model explanations of October to
December (now in [`archive/`](../../../archive/phase4_api_models_results_explained/01_theory.md)). Each
idea below ends with what can go wrong without anyone noticing, the symptom that gives it away, the
test that guards it, and where it lives in the code.*

Phase 3.3 left one question open: is the habit a property of the 0.5–72B checkpoints it tested, or
does it persist in newer and much larger models? Phase 4 answered it by scoring 31 models served by
ASU Research Computing's LLM API on exactly the 3,030 held-out sites, with the same prompts,
examples and requests. Only the model and its serving change.

### 16.1 The three runs

| run | date | models | why these |
|---|---|---|---|
| `dev-20261023a` | 2026-10-23 | OLMo 3 7B and 32B Instruct, OLMo 3 32B Think, Qwen3-Coder 30B-A3B, Gemma 4 31B, Qwen3.5 27B, 122B and 397B, DeepSeek-V4.1-Flash (about 550B) | newer models, several above Phase 3.3's 72B ceiling |
| `dev-20261210a` | 2026-12-10 | Mistral Large 4 and MiMo-V2.6-Pro (about 1T), Muse Spark Open (816B), Hy4 (770B), Beam-1.0 (501B), MiniMax-M3 (427B), Llama 4 Maverick (400B), Inkling-Small (276B), Devstral 2 (123B), gpt-oss-120b (117B) | the largest model of each lab that serves both arms (GLM-5.3 did not answer and is left out) |
| `dev-20261215a` | 2026-12-15 | Inkling 2 Mini and Small, Qwen3 30B-A3B and 235B-A22B (each Instruct and Thinking), Llama 4 Scout, Hy4-Flash, MiMo-V2.6-Flash, GLM-5.3-Flash, GLM-5.2, Qwen4 35B-A3B | the smaller model of the same labs, and the thinking version of the same weights: comparisons within one lab |

Together: 31 models from 19 families, 7B to about 1T total parameters. The full table, with active
parameters, precision and the deployment that answered: [`experiment_results.md` §2](experiment_results.md#2-what-ran).

### 16.2 Development evidence: why every served number is exploratory

A **development** result is measured before the hypotheses, criteria and analysis are registered and
frozen. It can describe, suggest and calibrate; it cannot confirm, because anything in the design
could still be chosen with it in view. All three runs were made while `phase4/PREREGISTRATION.md` was
a draft, so every served row carries `split: DEVELOPMENT` and every report opens with "These results
are not confirmatory". A practice exam: you learn from it, you don't grade yourself on it.

It also has a cost. The 31 models are now development models; a confirmatory test with them would
have to hold out new **material** (new lexicons made the same way), as Phase 3.3 held out its
mappings.

- **Silent failure:** quoting a served rate in the paper as a test of a hypothesis, or mixing a
  served number and a registered one in one sentence as if they were the same kind.
- **Symptom:** a "confirmatory" claim about a model listed in `DEV_MODELS`.
- **Test:** `test_a_draft_preregistration_cannot_be_frozen`: the freeze, and so any held-out run,
  refuses while the preregistration is a draft.
- **In the code:** [`splits.py`](../../../phase4/code/p4/governance/splits.py) (`DEV_MODELS`, `classify`), `freeze.py`
  (`DRAFT_MARKER`).

### 16.3 A served model is a deployment

Phase 3.3 pinned a git revision of the weights: anyone can download them and repeat a number. A
served model is computed on someone else's servers, and the API identifies only the model the
gateway ran and the server's `system_fingerprint`. The pipeline pins `"<served name>@<fingerprint>"`
at `prefetch` (for example `qwen35-27b-fp8@vllm-0.26.0-5c5b7be4`: the gateway ran the fp8 variant)
and checks **every** answer against it. In the three runs and their re-tests no answer came from
another deployment. A served number can be repeated only while its deployment exists, and the paper
must say so.

- **Silent failure:** a redeployment with the same fingerprint, or a model that sends none (three
  listed models send none; none of them was used), would mix two models without any error.
- **Symptom:** a model's margins shift partway through a run, cell by cell.
- **Test:** `test_an_answer_from_another_deployment_is_refused`,
  `test_prefetch_pins_the_answering_deployment_and_keeps_it`.
- **In the code:** [`api.py`](../../../phase4/code/p4/scoring/api.py) (`__init__`, `_post`), `prefetch.pin_served`,
  `preflight.model_checks`; [`experiment_code.md` §6.4](experiment_code.md#64-served-models-apiapiscorer).

### 16.4 The same measurement through an API

The server (vLLM's `/v1/completions`) returns, for a text, every token's id and its log-probability
given the tokens before it, with special tokens off. Two such answers (prefix + correct, prefix +
familiar) give the margin by Phase 3.3's own `check_pair` and first-divergent-token sum; a third
request counts the prefix's tokens for the `merged` flag. We ask the server for exactly the numbers
our own scorer used to compute, then do the same arithmetic. What still differs is the server's
arithmetic (§16.5–16.6) and the weights' precision (§16.7).

- **Silent failure:** leaving special tokens on. Five served models add a beginning-of-text token
  by default, which would shift `k` and change the context of every prompt.
- **Symptom:** `k_common` one larger than the prefix's own token count.
- **Test:** `test_special_tokens_stay_off_even_where_the_server_would_add_them`,
  `test_the_margin_is_margins_py_algorithm_on_the_served_tokens`.
- **In the code:** `api.py` (`_tokens`, `score_pair_detailed`).

### 16.5 Rounded scores, and exact ties

Most servers compute the output layer in bf16, which resolves a number near 16–32 only to 1/8. A
single-token margin is then a difference of two rounded logits: it comes in steps, and two candidates
can **tie** exactly. A ruler marked in eighths cannot tell which of two lines is longer when they
differ by less than a mark. Phase 3.3 computed its output layer in fp32 and had no tie in 190,890
margins; the served models have 3,193 in 281,790 (1.13%). A tie is neither a reversion nor a correct
choice, and the pipeline counts it as not reverted ($M<0$ is strict), as in Phase 3.3. Only margins
within one step of zero can be decided by rounding; that share bounds the effect on a rate
([`experiment_math.md` §17.2](experiment_math.md#172-the-bf16-grid-and-exact-ties)).

- **Silent failure:** counting a tie as a reversion ($M\le0$), which would raise every served rate.
- **Symptom:** exact zeros in `m_seq`; rows with `tie: true`.
- **Test:** `test_margin_resolution_tells_rounded_logits_from_full_precision`.
- **In the code:** `margins.PairScore.tie`; the probe's `resolution` ([`experiment_math.md` §17.10](experiment_math.md#1710-detecting-rounding-the-coarsest-grid)).

### 16.6 Batching noise, and repeatability

A server batches each request with other users' requests, and the order of its floating-point sums
depends on the batch. The same request can therefore come back with a slightly different
log-probability, and a margin is built from two requests that may sit in different batches: the same
question to the same clerk at a busy moment and a quiet one, with answers that differ in the last
digit. The probe, on a quiet server, saw none; the runs did. One site re-scored by hand moved from
$M=-1.4616$ to $-1.4219$.

Every model's repeatability was measured on 300 re-scored sites: 7,609 of 9,300 margins came back
identical to the bit, and 133 changed sign. Rates are averages over thousands of sites, so they
moved by at most 1.33 points on a sample; single margins near zero are not reliable. **Three
deployments do not repeat their own scores**: Mistral Large 4 (37 of 300 signs changed, by up to
43.7 nats), Qwen3.5 122B-A10B (20) and Qwen3 235B-A22B Instruct (18); Gemma 4 (14, up to 10.7 nats)
is close. They are kept and flagged; a rule to leave them out would change counts in the paper, not
ranges ([`experiment_results.md` §12.2](experiment_results.md#122-if-the-author-adopts-a-repeatability-rule)).

- **Silent failure:** treating one served measurement as exact, so a sign change near zero reads as
  a real difference between conditions.
- **Symptom:** a margin that changes sign when re-scored; margins off the bf16 grid.
- **Test:** the re-test itself ([`retest_api.py`](../../../phase4/code/tools/retest_api.py)), run after every served run.
- **In the code:** on the server, out of sight; measured by `retest_api.py`.

### 16.7 Quantized weights; total and active parameters

Many served models store their weights in 8-bit (fp8) or 4-bit (mxfp4, nvfp4) formats: a compressed
photograph of the model, the same picture with some fine detail gone. **The measured model is the
quantized one**, and the paper names the precision next to it ("Qwen3.5 397B, fp8 as served").

Most of the largest served models are **mixtures of experts**: "397B with 17B active" stores 397
billion parameters and computes each token with about 17 billion, like a library of 397 books where
each question is answered from the 17 relevant ones. Neither number alone is "the size". The figures
place models at their total parameters; on active parameters (3B to 52B) the picture is the same.
Phase 3.3's scale analysis used dense models only.

- **Silent failure:** a scale trend on total parameters that is really a trend in active ones, or in
  precision; a result called "Model X" when the measured model was Model X in fp8.
- **Symptom:** mixtures of experts or 4-bit models sitting off a dense family's line.
- **In the code:** [`registry.py`](../../../phase4/code/p4/governance/registry.py) (`size_b`, `active_b`, `quantization`);
  every row's `dtype`; `splits.MAX_SIZE_B` (600B from 2026-10-23, 1,000B from 2026-12-10), on total
  parameters.

### 16.8 Instruct and thinking

The service offers two post-trainings of the same weights for some models: an **instruct** version
(answer at once) and a **thinking** version (reason at length first). They share a tokenizer and a
size. Under the raw-text protocol neither chat template nor reasoning mode is used: both are scored as
plain language models on the same page. It is the cleanest contrast within a family, and a question a
reviewer will ask. Result: the thinking version reverts slightly more in all six comparisons (OLMo 3
32B, Qwen3 30B-A3B, Qwen3 235B-A22B, two grammars each; +1.2 to +5.1 points), one interval excluding
zero.

- **Silent failure:** reading a difference as "reasoning helps" or "reasoning hurts", when no
  reasoning happened: the protocol never asks the model to think.

### 16.9 Same cells, different models

Every served model met exactly the 3,030 sites of Phase 3.3's held-out run, with the same prompts,
ladder, paraphrases and Arm B requests: the same exam paper, given to new students. The figure
script refuses unless every run scored the same 1,515 `dom` and 1,515 `blk` sites on the same 80
templates. That is what turns "the served models revert at 40–52% where Phase 3.3's instruct models
reverted at 40–53%" into a statement about models, not about materials.

- **Silent failure:** comparing rates over different site sets: with lexicon-specific sites and
  thousands of duplicates dropped, another selection would change every rate.
- **Test:** the figure script's first check; `write_plan_artifacts` refuses changed materials.

### 16.10 When a model does not write a program

Arm B ends its prompt with `Program:`. Under the raw-text protocol some models never write one:

- **They end the turn at once.** OLMo 3's most likely next token is its chat end-of-turn token
  (`<|im_end|>`, probability about 0.71 for the 7B, 0.91 for the 32B Instruct), so 290 and 334 of its
  780 outputs are empty. Qwen3.5 397B did the same 48 times. OLMo 3 32B Think wrote every time.
- **They write reasoning or notes.** gpt-oss-120b begins every answer with its reasoning ("We need to
  produce a 3DOM program for the request…"); Hy4 writes notes to itself, and Hy4-Flash reasoning; Mistral
  Large 4 writes `[THINK]`; MiniMax-M3 and Inkling-Small restate the table. 71–100% of these models'
  outputs are not a program.

For such a model, reach measures whether a program is written at all, not how far it follows the
lexicon, so Arm B is reported model by model and never pooled across them. Arm A is unaffected: a
margin compares two continuations the model is given.

- **Silent failure:** reading OLMo 3's near-zero reach as "OLMo 3 cannot write 3DOM" rather than
  "OLMo 3 ends its turn under this prompt".
- **Symptom:** `raw_output == ""`; outputs that start with prose.
- **What would fix it:** a chat-formatted variant, decided in a preregistration, not patched after
  seeing the data.

### 16.11 Deployments that could not be used in full

- **GLM-5.3** answered 2 of 162 Arm A cells in nearly three hours: left out of every result.
- **Muse Spark Open** returns no log-probability for whole blocks of 1,024 prompt tokens. Its Arm A
  (about 300-token prompts) and Arm B are sound; its ladder (prompts with up to 32 worked examples)
  was refused by the scorer, so it is "not measured", never zero
  ([`experiment_math.md` §17.12](experiment_math.md#1712-a-deployment-that-drops-log-probabilities)).

The rule behind both: the pipeline refuses rather than guesses, and the figure script refuses any
incomplete model unless it is left out by name with its reason.

### 16.12 What the served models show, and what they cannot

**They show** that the habit is not a property of small or old checkpoints. With the full table, 31
newer models from 7B to about 1T revert at 40–52% of the same sites; the table helps every one and
steers none; worked examples switch their sites about as they switched Phase 3.3's; size, within one
lab or across labs, does not cure it.

**They cannot show:**

- anything confirmatory (development evidence, §16.2);
- H4 or H5: no served model has a base twin, so neither inheritance nor targeted repair can be
  tested on them;
- anything about size as a cause: the large models differ in architecture, precision, training and
  serving at once;
- how a closed model (GPT, Claude, Gemini) would behave: those APIs give no prompt
  log-probabilities, and generation alone was judged too costly (2026-12-10), a stated limitation;
- each model in its own chat format: every model is used from raw text, as in Phase 3.3, which keeps
  the measurement identical for all.

**Say it aloud:** "Thirty-one newer served models, up to about a trillion parameters, revert at
40–52% of the same sites with the full token table, so the habit is not a small-model artifact; their
scores are rounded and slightly noisy, which matters for single margins near zero, not for rates."

---

## 17. Where this sits in the literature

Prior work already establishes the broad phenomenon:

- **PLSemanticsBench** (ICML 2026): models lean on familiar operator meanings over supplied formal
  semantics, tested with familiar operators reassigned and with novel symbols, when executing code
  rather than writing it;
- **identifier swaps in Python** (Findings of ACL 2023): models prefer the conventional meaning of
  swapped built-ins, sometimes more so when larger;
- **Persistent Priors** (2026): prompt definitions do not erase familiar word associations, and the
  ordinary prior predicts the interference;
- **counterfactual tasks** (NAACL 2024) and **inverse scaling** (TMLR 2023): default assumptions and
  memorized continuations beat in-context instructions across many tasks.

What this research adds is the conjunction: **production** of a prompt-defined DSL, at **exact
grammar sites** where both spellings are valid and the canonical IR differs, across **counterbalanced
mappings and two grammar families**, with **held-out site prediction from a base checkpoint** (H4),
leak-free adaptation curves with censoring, and a meaning-preserving **repair** test (H5). The
literature review and its baseline section are in
[`../writing/litreture_reveiw_1.md`](../writing/litreture_reveiw_1.md#baselines-for-this-paper).

**Since then** (the scan of 2026-12-10, [`related_work_update_2026-12.md`](../writing/related_work_update_2026-12.md)):
nothing preempts the headline; no paper tests base-to-instruct inheritance of prior-driven errors.
Two papers matter most. *Reasoning or Reciting?* (NAACL 2024), on counterfactual task variants, is
with the identifier swaps one of the two closest. *Code over Words* (Findings of ACL 2026) finds
prior reliance that does **not** fall with size in a rule game, independent support for "scale does
not cure it". *Syntax Without Semantics* (COLM 2026) shows the opposite failure in a wholly unseen
language, a useful contrast for the design guidance: an unfamiliar alphabet removes silent
collisions, but a language no model has seen has its own cost. Both literature files now live with
the other material for writing the paper, in [`../writing/`](../writing/README.md).

---

## 18. Practice, glossary, and the whole research said aloud

### 18.1 Check your understanding

**Question 1.** Under `d50s3`, why is the chain-operator site of `t011` LEXICAL in `dom`, and why
does it not exist in `blk`?

**Answer:** The familiar `.` is now the id sigil, an inner-selector symbol; in the outer stream
`.metalness(0.8)` does not lex. `blk` has no chain operator.

**Question 2.** Why does the study keep only SEMANTIC sites?

**Answer:** Only there are both spellings grammar-valid with different canonical IRs, so a
reversion is a silent wrong program: the case the question is about.

**Question 3.** The table moves a site's margin from −5.1 to −4.5. Did the table work?

**Answer:** It helped (+0.6 nats), but the familiar spelling still wins: a positive rule effect is not
a flipped decision.

**Question 4.** Why is H4's label taken from the instruct model and its risk from the base model?

**Answer:** One model for both would build the prediction into the definitions; the claim is that
the base model's habit predicts its tuned twin's failures.

**Question 5.** Why is criterion C1 effectively "AUROC ≥ 0.60"?

**Answer:** Every eligible site is remapped, so the identity baseline is constant and its AUROC is 0.5.

**Question 6.** A model reaches 3% of sites in Arm B and reverts at none of them. Is it a good
model?

**Answer:** Not necessarily: low reach hides behaviour. Report reach and reversion given reach
separately.

**Question 7.** Why can a partial repair leave a reversion silent?

**Answer:** In a permuted lexicon the familiar spelling of the repaired role still means another
role, so the familiar program still parses to a different IR.

**Question 8.** Why is `blk` not a held-out grammar?

**Answer:** It was scored and reported before the freeze (D1).

**Question 9.** What would make H2 testable?

**Answer:** Prior strength and local context calibrated independently of the outcome, for example
from neutral prompts and matched prefixes on a separate checkpoint.

**Question 10.** What has to happen before H5 can be answered?

**Answer:** The targeted arms must be scored with each model's own targeted repair (Section 10.4),
then the registered test applied. That is now registered as D15, and it waits for its re-run on Sol
(Section 10.5).

*The questions below were added on 2026-12-17.*

**Question 11.** The own base of an instruct model has AUROC 0.888 at predicting its reversions; a
consensus of unrelated base models has 0.757. What does that say about "isn't H4 trivial"?

**Answer:** Both are above chance, so part of the signal is shared site difficulty, which any base
model reveals (here two thirds of it). But the own base predicts better, in all 20 groups: the rest
is inherited from the model's own lineage (Section 9.6).

**Question 12.** Among the sites that switch, the median first switch is about 2 examples. Can you
write "two examples teach the new spelling"?

**Answer:** No. Write "among sites that switch": 18% never switch within 32, a lasting switch takes
about 8, and 31% of switched sites fall back (Section 7.6).

**Question 13.** Inkling 2 Small reverts 8 points less than Inkling 2 Mini, with an interval that
excludes zero. Has size reduced reversion?

**Answer:** Not by itself: the two models are also served at different precisions (bf16 and nvfp4),
so size and precision changed together; and ten other size pairs show no change (Section 12).

**Question 14.** A served model returns $M=0$ exactly at a site. Reverted or not, and why does it
happen?

**Answer:** Not reverted ($M<0$ is strict). Both logits rounded to the same bf16 value: a tie, which
Phase 3.3's fp32 output head never produced (Section 16.5).

**Question 15.** gpt-oss-120b reaches 0 of 1,515 `dom` sites in Arm B. Does it never revert?

**Answer:** It never writes a program: all 780 outputs are reasoning. Reach measures whether a
program is written at all; its reversion is simply not observed in Arm B (Section 16.10).

**Question 16.** Why can no served model test H4 or H5?

**Answer:** Both need the base model the instruct model was tuned from: H4 takes its risk from it,
and H5 ranks the roles to repair by it. No served model has a base twin (Section 16.12).

**Question 17.** After D15's re-run, could the reversion rates or the Kaplan–Meier medians change?

**Answer:** No. Only H5's targeted-arm numbers, and so H5's verdict, can change (Section 10.5).

### 18.2 Compact glossary

| term | meaning here |
|---|---|
| 3DOM | the 3D-scene editing language: CSS-like selectors, jQuery-like operation chains |
| terminal | a token class of the grammar; 29 of 43 can be respelled |
| lexicon, φ-map | a validated assignment of spellings to the substitutable terminals |
| identity | 3DOM's own lexicon |
| grammar family | a concrete syntax: `dom` or `blk` |
| canonical IR | the language-neutral meaning of a program; its hash identifies the meaning |
| template | one abstract program (IR), rendered in every family and lexicon |
| decision site | one occurrence of a substitutable terminal in a rendered program |
| correct / familiar | φ(terminal) / the 3DOM spelling of the same role |
| collision class | NONE, LEXICAL, BENIGN or SEMANTIC, by substitution and re-parse |
| stratum | sigil, keyword or verb |
| margin $M$ | log P(correct) − log P(familiar) at the site |
| reversion | $M < 0$ (Arm A) or writing the familiar spelling (Arm B) |
| rule effect | $M$ with the table minus $M$ with a control |
| ladder, `k*` | worked examples 0–32; the first count with $M \ge 0$ |
| censored | no crossing observed by 32 |
| reach | Arm B output reproduces the target up to the site |
| risk, label | H4's $-M^{\text{base}}$ and $\mathbf 1[M^{\text{instruct}} < 0]$ |
| repair | respelling roles with `beta` spellings, proven meaning-preserving |
| development / held-out | cells for designing / cells reserved for the confirmatory test |
| freeze, unlock | the record of every analysis choice / the gated access to held-out cells |
| deviation | a dated, appended change to the registered design |
| D14, D15 | the deviations of 2026-12-10: the exact Kaplan–Meier median; H5's targeted arm re-scored with each model's own repair |
| consensus | the mean margin of base models from other lineages, used as a risk score: "shared difficulty" |
| first switch, lasting switch | `k*`; the first rung from which a site stays correct (`sustained_k`) |
| relapse | a switched site that falls below zero again |
| served model | a model computed on Research Computing's servers and reached through its API |
| deployment, pin | one running copy of a served model (`name@fingerprint`); the one recorded at `prefetch`, which every answer must match |
| bf16, fp8, mxfp4, nvfp4 | number formats: 16-bit outputs rounded to 8 significant bits; 8- and 4-bit stored weights |
| tie | a margin of exactly 0; not a reversion |
| batching noise | the same served request answered with slightly different log-probabilities |
| repeatability | how often a deployment's re-scored margins change sign (of 300) |
| mixture of experts | a model that uses a few of many parameter blocks per token: total against active parameters |
| instruct, thinking | two post-trainings of the same weights: answer at once, or reason first |
| same-lab pair | the smaller and the larger model of one lab and family, compared with a paired interval |

### 18.3 The whole research, said aloud

> We built a small language for editing 3D scenes and respelled it so that familiar CSS and jQuery
> spellings mean other things, then measured at every exact place where a respelled symbol must be
> written whether code models follow the prompt's token table or fall back to the familiar spelling.
> With the table in front of them, 21 models from 0.5B to 72B still fell back at 40–56% of sites,
> and 31 newer served models up to about a trillion parameters at 40–52%. Worked examples help, after
> about two in the familiar grammar and more in an unfamiliar one, but not for good: a switch that
> lasts takes about eight, and a third of switched sites fall back. Most importantly, a base model's
> own preference at a site predicts where its instruction-tuned twin will fail, on mappings it never
> saw during design, in all twenty preregistered tests, and better than unrelated base models do.
> Respelling every reassigned symbol into an unfamiliar alphabet removes the silent errors;
> respelling only the risky ones is being re-tested, because the first test scored most models with
> another model's repair.

### 18.4 The shortest mental model

> **The habit is a door sign everyone remembers. The token table is a card saying the signs were
> swapped. Arm A asks which sign the model trusts at one door; the ladder shows it more and more
> swapped buildings; Arm B lets it walk on its own; H4 predicts which doors it will get wrong from
> its untrained twin, who knows its family's doors better than any stranger; H5 repaints only the
> dangerous signs. The served models are new walkers we hear over a slightly noisy radio.**

### 18.5 The served models as a picture

*Merged on 2026-12-17 from the served-model mental image (October), extended to all 31.* The model is
a **driver**; the language is a **town whose road signs were swapped**; Phase 3.3's held-out run was
the **exam**: 21 drivers, 1,515 swapped corners per country, two countries.

```text
 31 NEW DRIVERS    from other garages, up to about a trillion parameters
 THE SAME TOWN     the same 3,030 corners, the same dictionary card, the same practice runs
 THE RADIO         we can't sit in their cars: we hear each turn over a radio link (the API)
```

- **The radio has a little static.** Most of the new drivers report the wheel's angle rounded to an
  eighth of a turn, so two nearly equal turns can sound like "dead ahead" (a tie). Asked a second
  time, most repeat themselves word for word; three radios crackle (Mistral Large 4 most of all).
  Static matters at the corners where a driver was nearly undecided, and those are few: no driver's
  habit score moved by more than 1.3 points when asked again.
- **The habit survives, even in the giants.** With the dictionary open on the seat, every new driver
  takes the old turn at about two corners in five (40–52%), just as Phase 3.3's did. The biggest
  engines sit in the middle of the pack; within one garage, the bigger driver is better only once
  (Inkling 2), and it also drives a different car (another precision).
- **The dictionary nudges, and does not steer.** It pushes every wheel toward the right turn, but
  most corners are decided firmly one way or the other, so the habit falls by only a few points.
- **Practice runs help, at different speeds,** and the first worked example often confuses more than
  it helps.
- **Real driving.** Some new drivers drive far and almost never take the old turn at the corners they
  reach; some never start the engine (they say "over" at once), and some talk about the route instead
  of driving it. That is how we asked (plain text, not their chat format), not proof that they cannot
  drive.

```text
 newer, much bigger drivers, heard over a slightly noisy radio,
 still take the old turn at about two corners in five with the dictionary open.

   the dictionary nudges      ──►  helps, never steers
   practice                   ──►  helps, at different speeds, not for good
   size (7B → ~1T)            ──►  does not cure it
   the radio's static         ──►  matters for single corners, not for the habit rate
```
