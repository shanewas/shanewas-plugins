---
name: ai-detection
description: "Detect AI-generated text via perplexity, burstiness, stylometric features."
---

# AI Detection Skill

## Purpose

Estimate the percentage probability that a given text was AI-generated. Combines multiple detection methods for robust scoring.

## Detection Methods

### 1. Perplexity (GPT-2 based)
- Measures text predictability
- Lower perplexity = more likely AI
- Human: >80 | AI: 15-35

### 2. Burstiness
- Sentence length variation
- Low burstiness = more likely AI
- Human: 0.6-1.2 | AI: 0.2-0.4

### 3. Stylometric Features (6 signals)
- noun_pronoun_ratio (AI > 0.72)
- function_word_diversity (AI < 0.38)
- sentence_opener_variance (AI < 0.70)
- avg_word_length (AI > 4.4)
- pos_bigram_diversity (AI < 0.68)
- conjunction_density (AI > 0.045)

### 4. Weighted Final Score
```
AI_Score = 0.40 × perplexity_signal
         + 0.25 × burstiness_signal
         + 0.35 × stylometric_signal
```

## Usage

```bash
# Check text from file or stdin
python3 skills/ai-detection/detect.py "Your text here"

# JSON output (for agentic use)
python3 skills/ai-detection/detect.py "Your text here" --json

# Check a file
python3 skills/ai-detection/detect.py --file /path/to/file.txt
```

## Output Format

```
🔴 LIKELY AI — AI Score: 73.2% | Confidence: HIGH

Perplexity:  24.5  [████████████████████  AI signal]
Burstiness:  0.31  [███████░░░░░░░░░░░░░░  Low variation]
Stylometric: 68%   [████████████████████  Strong AI pattern]

Flags:
  • Uniform sentence structure (low burstiness)
  • Low perplexity — text is highly predictable
  • Function word diversity below human baseline

Suggestions to lower score:
  • Add sentence length variation
  • Use more first-person pronouns
  • Include specific anecdotes
  • Break formal paragraph patterns
```

## Verdict Thresholds

| Score  | Label | Action |
|--------|-------|--------|
| < 30%  | ✅ LIKELY HUMAN | Safe to post |
| 30–55% | ⚠️ UNCERTAIN | Review flagged features |
| > 55%  | 🔴 LIKELY AI | Rewrite suggested |

## LinkedIn Post Workflow

Before posting daily LinkedIn content:
1. Generate draft post
2. Run `detect.py --json` on the draft
3. If score > 55%: apply rewrite suggestions
4. If score < 30%: post with confidence
5. Log score to `memory/YYYY-MM-DD.md`

## Cron Integration

```bash
# autonomy:daily-linkedin-check (runs before posting time)
# Checks pending post drafts and scores them
```

## Limitations

- Short text (<100 words): confidence drops significantly
- Non-native English: may inflate AI score (false positive risk)
- Edited/humanized AI text: harder to detect
- No single score is definitive — use as guidance, not proof

## Research grounding

The statistical signals above catch the *probabilistic* signature of AI text. For the *semantic* and *structural* signatures (slop-word lists, trigram overrepresentation, the academic taxonomy of "slop" as a quality construct, and the Antislop suppression algorithms), see `references/ai-slop-detection-research-2025-2026.md`. That file documents the word lists, the Shaib 2025 taxonomy (3 themes, 7 codes, annotator agreement scores), the Antislop sampler + FTPO, the mode-collapse root cause, and the limits of automated detection. Read it when you need to explain *why* the score is what it is, or when you need to combine statistical + semantic signals for a high-stakes verdict.
