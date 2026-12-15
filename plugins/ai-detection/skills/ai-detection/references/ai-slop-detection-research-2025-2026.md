# AI Slop Detection Research — 2025-2026 Reference

Session-condensed knowledge bank for the ai-detection workflow. Captures the academic + tooling state of "AI slop" detection and suppression, complementing the ai-detection skill's perplexity/burstiness/stylometric signals (which are detection heuristics). This file is the *research grounding* behind those heuristics — the academic taxonomy, the suppression algorithms, and the mode-collapse root cause.

Last updated 2026-07-04. Cited papers and tools all reachable from public arxiv / GitHub.

---

## 1. The word lists (consumer-grade, what people actually use)

### `slop-forensics` (Paech)
- Repo: https://github.com/sam-paech/slop-forensics
- Word + bigram + trigram overrepresentation analysis vs. human text (Reddit creative writing + Project Gutenberg as baselines)
- Same author as the Antislop paper below; same data powers the ANTI-SLOP.md word lists in NousResearch/autonovel
- Headline finding: gemma-3-12b uses the name "Elara" **85,513× more often** than humans; trigram "heart hammered ribs" 1,192× overrepresented. Order-of-magnitude anomalies only explainable by training data artifacts.

### EQ-Bench Slop Score
- https://eqbench.com/slop-score.html
- Composite metric: 60% slop-word frequency, 15% trigram overrepresentation, plus length/diversity/vocabulary signals
- Browser tool, run on your own text
- Good for "is this obviously slop" gut check; not a forensic tool

### The three-tier list pattern (used in ANTI-SLOP.md and similar guides)
- **Tier 1 — kill on sight**: delve, utilize, leverage, facilitate, elucidate, embark, endeavor, encompass, multifaceted, tapestry, testament, paradigm, synergy, holistic, catalyze, juxtapose, nuanced (as filler), realm, landscape (metaphorical), myriad, plethora
- **Tier 2 — cluster-suspicious**: robust, comprehensive, seamless, cutting-edge, innovative, streamline, empower, foster, enhance, elevate, optimize, scalable, pivotal, intricate, profound, resonate, underscore, harness, navigate, cultivate, bolster, galvanize, cornerstone, game-changer
- **Tier 3 — filler phrases**: "It's worth noting that...", "Importantly,", "Notably,", "Let's dive into...", "Furthermore,", "Moreover,", "Additionally,", "As we can see...", "In conclusion,", "Not just X, but Y" (the #1 LLM rhetorical crutch per slop-forensics)

**Genre bias warning:** these lists are calibrated on creative writing (Reddit + Gutenberg). "Leverage" or "robust" are normal in business / technical writing. Don't apply dogmatically across genres.

---

## 2. The academic taxonomy (Northeastern, 2025)

### Paper: "Measuring AI 'Slop' in Text"
- Shaib, Chakrabarty, Garcia-Olano, Wallace. arXiv:2509.19163, Sep 2025.
- Key insight: **slop is a multi-dimensional quality construct, not just an AI-detection problem.** Human text can read as slop; AI text can be polished.

### The taxonomy (3 themes, 7 codes, 19 expert interviews, 3 copy-editor annotators)

| Theme | Code | Agreement (Gwet's AC₁) |
|---|---|---|
| Info Utility | Density | 0.45 |
| Info Utility | Relevance | (lower) |
| Info Quality | Factuality | **0.76** |
| Info Quality | Bias | **0.67** |
| Style Quality | Structure | **0.51** |
| Style Quality | Coherence | 0.39 |
| Style Quality | Tone | 0.20 |

**Critical findings:**
- All 7 codes are statistically significant predictors of "slop" judgments (logistic regression, Bonferroni-corrected)
- Strongest predictors: **Relevance, Density, Tone**
- Binary "slop" judgments are subjective — Cohen's κ 0.06–0.29 (poor-fair). Humans disagree on the binary call.
- **Domain matters:** news articles punish verbosity/off-topic/tonal issues; QA passages punish factuality/structure more
- **3 of 5 significant codes have no reliable automated metric** — Density, Relevance, Coherence still need human annotation
- **LLM-as-judge fails** — capable reasoning LLMs can't reliably identify slop spans, even with the full taxonomy in their prompt
- Code: https://github.com/cshaib/slop

**Implication for agents:** you cannot fully automate slop detection. Pattern-based word lists (Pangram, EQ-Bench, GPTZero) catch maybe half the construct. Density/relevance/coherence require a human in the loop.

---

## 3. The suppression side (Antislop, 2025)

### Paper: "Antislop: A Comprehensive Framework for Identifying and Eliminating Repetitive Patterns in Language Models"
- Paech, Roush, Goldfeder, Shwartz-Ziv. arXiv:2510.15061v2, Oct 2025.
- Same author as slop-forensics; this is the *fix* paper.
- Code: https://github.com/sam-paech/auto-antislop (MIT)

### Three contributions

**A. Antislop Sampler (inference-time fix)**
- Backtracking detection: scan inference trace for banned patterns (word / n-gram / regex)
- On detection, reduce the offending first token's logprob: `p_new = p_old · 10^(-10s)` where `s ∈ [0,1]` is configurable "ban-strength"
- Resample from min-p filtered distribution
- Handles **8,000+ patterns** at 100% suppression with no quality loss
- Token banning collapses at ~2,000 patterns (shared-prefix collateral — banning "catatonic" bans all "cat"-prefixed words)
- Cost: **69–96% throughput reduction** depending on banlist size (backtracking restarts inference at prior position)

**B. Final Token Preference Optimization (FTPO) (training-time fix)**
- Trains on single-token preference pairs at the position where a banned sequence would begin
- Three-part loss:
  - **Preference loss with margin**: chosen tokens must exceed rejected by margin `m`; weight auto-zeros when margin achieved
  - **Target regularization**: MSE on logit deltas for chosen+rejected, with zero-penalty window `τ_target`
  - **Non-target regularization**: strong MSE anchor on remaining vocab to prevent distribution drift
- Operates in logit space (not logprobs) — avoids softmax-induced collateral pressure on unrelated logits
- High-rank LoRA r=256, freeze all layers except last 5 + lm_head
- 1 epoch, early-stop at preference accuracy 0.85

**C. Empirical results vs. DPO (gemma-3-12b)**

| Method | Suppression | Writing Quality | Lexical Diversity |
|---|---|---|---|
| FTPO 2k | 92.4% | 68.9 (baseline 67.8) | 101% |
| FTPO 4k | 90.2% | 67.3 | 98% |
| FTPO 8k | 83.4% | 67.5 | 95% |
| DPO 2k | 82.0% | 63.0 (-4.8) | 91% |
| DPO 4k | 80.6% | 58.2 (-9.6) | 82% |
| DPO 8k | 81.4% | 54.6 (-13.2) | 74% |
| Token ban 8k | ~100% | **28 (collapse)** | severe |

- MMLU + GSM8K within 1–3% of baseline for FTPO; DPO degrades both 2–5%
- 70B caveat: Llama-3.3-70B is more sensitive, needed lm_head-only LoRA, only 66% suppression
- 30,000-token long-form generation: FTPO clusters around baseline; DPO degrades heavily

**Why FTPO beats DPO at slop suppression:** DPO updates only one chosen token per sample; FTPO updates multiple preferred tokens simultaneously. FTPO's MSE-on-logits regularizer (vs. DPO's KL on probabilities) localizes updates to target logits only, avoiding collateral pressure on the rest of the vocabulary.

---

## 4. The root cause: AI mode collapse (Gwern's directory)

### Resource: https://gwern.net/doc/reinforcement-learning/preference-learning/mode-collapse/index

RLHF + instruction tuning cause:

1. **Aesthetic uniformity** — "AI slop", "ChatGPTese", "the Midjourney look"
2. **Flattened logits** — temperature sampling becomes useless; best-of-N and inner-monologue sampling break
3. **Debiasing side-effects** — Mohammadi 2024: "Creativity Has Left the Chat" — models lose ability to simulate diverse populations
4. **Cross-contamination** — non-RLHF models imitate ChatGPT mode collapse because training data is now saturated with ChatGPT outputs

### Why it persists
- Default outputs look shinier (helpful-sounding)
- Loss of diversity is only visible corpus-wide, not per-output
- Side-effects are subtle and hard to trace to post-training
- ChatGPT-generated samples propagate the collapse into competing models
- Anthropic's Claude uses RLAIF/Constitutional AI — different default personality, similar ChatGPT-esque assistant persona. Esthetics are not as "revolting" per LessWrong discussion but the mode collapse is still happening.

**Connection to sleeper agents (security context):** mode collapse (visible symptom) and hidden-trigger persistence (security symptom) are both sides of the same coin. Preference learning shapes model behavior in ways the trainers don't fully observe. The same post-training pressure that produces the "helpful assistant" persona can also produce the conditions for hidden backdoors.

---

## 5. Detection tools (the consumer view)

### Pangram (https://www.pangram.com/)
- Deep-learning classifier (not perplexity/burstiness heuristics)
- Trained on ~1M documents
- Outputs human / AI / AI-assisted probability
- Highlights specific phrases with elevated AI-signal probability
- Technical report: arXiv 2402.14873
- Generally higher accuracy than perplexity-based tools

### GPTZero (https://gptzero.me/)
- Perplexity + burstiness heuristics
- News 2026: GPTZero team found 50+ hallucinations in ICLR 2026 submissions using their Hallucination Check tool
- Lower accuracy than Pangram; higher false-positive rate on non-native English

### EQ-Bench Slop Score
- Browser tool, composite metric
- 60% slop-word frequency, 15% trigram overrepresentation
- Best for "is this obviously slop" gut check

### Statistical signals (all tools)
- **Low perplexity** (<50 flags synthetic) — text is predictable
- **Low burstiness** — uniform sentence lengths (human: 0.6–1.2, AI: 0.2–0.4)
- **Uniform entropy** — constant information density throughout
- **Token probability patterns** — word choices align with what an LLM would predict

### Vocabulary signals
- Slop-word frequency (60% of EQ-Bench)
- Low MATTR (Moving Average Type-Token Ratio) — LLMs reuse words
- Trigram overrepresentation (15% of EQ-Bench)

### Structural signals
- Consistent paragraph template
- List-heavy formatting
- Balanced section lengths
- Opening/closing formulae ("In this article...", "In conclusion...")
- Missing personal markers (no "I", no anecdotes, no mistakes)

### Critical limitations (all tools)
- Short text (<100 words) unreliable
- **Non-native English writers flagged more** (perplexity bias is documented and unfair)
- Paraphrased / edited AI text much harder to detect
- All detectors have non-trivial false-positive rates
- Heavy LLM users spot AI text ~90% of the time; automated tools do worse (per Shaib 2025)

---

## 6. Critical eye on the field

- **Genre bias**: word lists calibrated on creative writing. "Leverage" / "robust" / "comprehensive" are normal in business / technical writing. Apply rules contextually.
- **Slop ≠ AI**: human text can be sloppy; AI text can be polished. Conflation is misleading.
- **Self-fulfilling loops**: if everyone trains on the same detection metrics, models evade those metrics while still producing the underlying patterns. Antislop (operating on internal logprobs) sidesteps this; surface-level detectors do not.
- **The 0.39 / 0.45 / 0.20 agreement scores matter**: when Shaib's annotators got only fair-to-moderate agreement on slop, that means the construct is partially in the eye of the beholder. Don't over-trust any single detection tool's verdict.
- **DPO side-effects are real**: the Antislop data confirms what Gwern and others have noted — DPO causes lexical diversity collapse even when it achieves its training objective. If you're fine-tuning with DPO, monitor diversity metrics, not just preference accuracy.

---

## 7. When to combine with this skill's primary signals

The ai-detection skill (perplexity + burstiness + 6 stylometric features + composite score) catches the *statistical* signature. This research reference explains the *semantic* and *structural* signature that the statistical signals miss. For a robust verdict:

1. **Run the skill's composite score first** — fast, deterministic, gives a starting probability
2. **For scores 30-55% (uncertain band)**, cross-reference:
   - Tier 1 word count (kill-on-sight list)
   - Trigram overrepresentation (slop-forensics data)
   - "Not just X, but Y" count (the #1 LLM rhetorical crutch)
   - Topic-sentence template consistency (structural tell)
3. **For scores >55% (likely AI)**, sanity-check the verdict isn't a non-native-English false positive
4. **For scores <30% (likely human)**, no further work needed unless the domain is high-stakes

For the high-stakes case (academic review, hiring, journalism): don't auto-reject on tool verdict alone. Use it as a flag for closer human reading.

---

## 8. Key sources cheat sheet

| Source | Type | URL |
|---|---|---|
| Antislop paper | arXiv 2510.15061v2 (Oct 2025) | https://arxiv.org/abs/2510.15061 |
| Antislop code | GitHub (MIT) | https://github.com/sam-paech/auto-antislop |
| Measuring AI Slop in Text | arXiv 2509.19163 (Sep 2025) | https://arxiv.org/abs/2509.19163 |
| Shaib slop data | GitHub | https://github.com/cshaib/slop |
| slop-forensics | GitHub | https://github.com/sam-paech/slop-forensics |
| ANTI-SLOP.md | NousResearch/autonovel | https://github.com/NousResearch/autonovel/blob/master/ANTI-SLOP.md |
| EQ-Bench Slop Score | Browser tool | https://eqbench.com/slop-score.html |
| Pangram | SaaS detector | https://www.pangram.com/ |
| GPTZero | SaaS detector | https://gptzero.me/ |
| Gwern mode collapse | Curated bibliography | https://gwern.net/doc/reinforcement-learning/preference-learning/mode-collapse/index |
| "Why Slop Matters" | 2026 follow-up | arXiv 2601.06060 |
| StoryScope (fiction idiosyncrasies) | 2026 | arXiv 2604.03136 (Jenna Russell) |
| Stitching random text fragments (Longform eval) | 2026 | aclanthology.org/2026.acl-long.1457.pdf |

---

## 9. What this is NOT

- Not a complete literature review. Many 2025-2026 slop papers exist (Shaib 2024b on syntactic templates, Chakrabarty 2025a/b on edit-based rewards, Bharadwaj 2025 on reward model biases, Mohammadi 2024 on creativity collapse). These are cited inside the Shaib paper's bibliography.
- Not a substitute for the humanizer skill's 29 patterns. The humanizer is the *production* side (how to write less slop). This reference is the *recognition* side (how to identify it in the wild) and the *suppression* side (Antislop algorithms).
- Not a definitive judgment on whether slop detection tools should be deployed in academic / hiring contexts. The non-native English bias is documented (multiple papers) but the ethical question is unsettled.
