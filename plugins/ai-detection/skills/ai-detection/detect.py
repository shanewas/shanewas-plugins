#!/usr/bin/env python3
"""
AI Text Detection — Perplexity + Burstiness + Stylometric Features
Fused into single AI% score.
"""

import sys
import json
import argparse
import re
import math
from collections import Counter

VENV_BIN = "/data/.openclaw/workspace/.venv/ai-detect/bin/python3"

# ─── Perplexity (GPT-2) ────────────────────────────────────────────────────────

def compute_perplexity(text: str) -> float:
    """Compute perplexity using GPT-2 via transformers (CPU)."""
    try:
        import torch
        from transformers import GPT2LMHeadModel, GPT2Tokenizer
    except ImportError:
        return _compute_perplexity_fallback(text)

    try:
        model = GPT2LMHeadModel.from_pretrained("gpt2")
        tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
        model.eval()

        encodings = tokenizer(text, return_tensors="pt", truncation=True, max_length=1024)
        input_ids = encodings.input_ids

        with torch.no_grad():
            outputs = model(input_ids, labels=input_ids)
            loss = outputs.loss.item()

        return math.exp(loss)
    except Exception as e:
        print(f"[perplexity warn] {e}", file=sys.stderr)
        return _compute_perplexity_fallback(text)


def _compute_perplexity_fallback(text: str) -> float:
    """
    Fallback perplexity estimator when transformers unavailable.
    Uses word frequency entropy as proxy — lower = more regular = more AI-like.
    """
    words = text.lower().split()
    if len(words) < 3:
        return 50.0  # uncertain for very short

    freq = Counter(words)
    total = len(words)
    entropy = -sum((f / total) * math.log2(f / total) for f in freq.values() if f > 0)

    # Normalize: human-like entropy for English ~4-7 bits
    # AI-like is lower (more repetitive)
    normalized = max(0, min(100, (entropy / 6.5) * 100))
    # Invert: low entropy = likely AI → map to 50-100 perplexity range
    return 50 + (100 - normalized) * 0.5


# ─── Burstiness ────────────────────────────────────────────────────────────────

def compute_burstiness(text: str) -> float:
    """
    Coefficient of variation of sentence lengths.
    Human writing: high variation (0.6–1.2)
    AI writing: uniform (0.2–0.4)
    """
    sentences = [s.strip() for s in re.split(r'[.!?]+', text) if s.strip()]
    if len(sentences) < 2:
        return 0.5  # uncertain

    lengths = [len(s.split()) for s in sentences]
    mean_len = sum(lengths) / len(lengths)
    variance = sum((l - mean_len) ** 2 for l in lengths) / len(lengths)
    std_dev = math.sqrt(variance)

    if mean_len == 0:
        return 0.5
    return std_dev / mean_len


# ─── Stylometric Features ─────────────────────────────────────────────────────

STANDARD_FUNCTION_WORDS = {
    'the', 'a', 'an', 'and', 'or', 'but', 'if', 'then', 'of', 'to', 'in',
    'for', 'on', 'with', 'at', 'by', 'from', 'as', 'is', 'was', 'are',
    'were', 'been', 'be', 'have', 'has', 'had', 'do', 'does', 'did',
    'will', 'would', 'could', 'should', 'may', 'might', 'must', 'shall',
    'i', 'you', 'he', 'she', 'it', 'we', 'they', 'what', 'which', 'who',
    'this', 'that', 'these', 'those', 'my', 'your', 'his', 'her', 'its',
    'our', 'their', 'me', 'him', 'us', 'them'
}

STANDARD_CONJUNCTIONS = {
    'and', 'but', 'or', 'nor', 'for', 'yet', 'so', 'because',
    'although', 'while', 'if', 'when', 'where', 'unless', 'until',
    'however', 'therefore', 'moreover', 'furthermore', 'nevertheless'
}


def compute_stylometric(text: str) -> dict:
    """Compute 6 stylometric features. Returns dict + overall AI% signal."""
    words = text.lower().split()
    words_alpha = [w for w in words if w.isalpha()]

    if len(words) < 3:
        return _empty_stylometric()

    # 1. Noun/Pronoun ratio
    nouns = sum(1 for w in words_alpha if w not in STANDARD_FUNCTION_WORDS)
    pronouns = sum(1 for w in words if w in {'i', 'you', 'he', 'she', 'it', 'we', 'they', 'me', 'him', 'us', 'them', 'my', 'your', 'his', 'her', 'its', 'our', 'their'})
    noun_pronoun_ratio = nouns / max(pronouns, 1)

    # 2. Function word diversity
    func_words_in_text = [w for w in words if w in STANDARD_FUNCTION_WORDS]
    if len(func_words_in_text) > 0:
        func_diversity = len(set(func_words_in_text)) / len(func_words_in_text)
    else:
        func_diversity = 0.0

    # 3. Sentence opener variance
    sentences = [s.strip() for s in re.split(r'[.!?]+', text) if s.strip()]
    openers = []
    for s in sentences:
        first_word = s.split()[0].lower() if s.split() else ''
        openers.append(first_word)
    if len(openers) > 1:
        opener_variance = len(set(openers)) / len(openers)
    else:
        opener_variance = 1.0

    # 4. Average word length
    avg_word_len = sum(len(w) for w in words) / len(words)

    # 5. POS bigram diversity (proxy: unique word bigrams / total bigrams)
    if len(words) > 1:
        bigrams = [f"{words[i]} {words[i+1]}" for i in range(len(words) - 1)]
        pos_bigram_diversity = len(set(bigrams)) / len(bigrams)
    else:
        pos_bigram_diversity = 1.0

    # 6. Conjunction density
    conj_count = sum(1 for w in words if w in STANDARD_CONJUNCTIONS)
    conjunction_density = conj_count / len(words)

    # Compute AI signal per feature (0=human, 1=AI)
    ai_noun_ratio = min(1.0, max(0.0, (noun_pronoun_ratio - 0.3) / 0.5)) if noun_pronoun_ratio > 0.3 else 0.0
    ai_func_div = max(0.0, 1.0 - (func_diversity / 0.5)) if func_diversity < 0.5 else 0.0
    ai_opener_var = max(0.0, 1.0 - (opener_variance / 0.75)) if opener_variance < 0.75 else 0.0
    ai_word_len = max(0.0, min(1.0, (avg_word_len - 4.0) / 2.0)) if avg_word_len > 4.0 else 0.0
    ai_pos_bigram = max(0.0, 1.0 - (pos_bigram_diversity / 0.8)) if pos_bigram_diversity < 0.8 else 0.0
    ai_conj = max(0.0, min(1.0, (conjunction_density - 0.03) / 0.03)) if conjunction_density > 0.03 else 0.0

    stylometric_signal = (
        ai_noun_ratio * 0.15 +
        ai_func_div * 0.20 +
        ai_opener_var * 0.15 +
        ai_word_len * 0.15 +
        ai_pos_bigram * 0.20 +
        ai_conj * 0.15
    )

    return {
        "noun_pronoun_ratio": round(noun_pronoun_ratio, 3),
        "function_word_diversity": round(func_diversity, 3),
        "sentence_opener_variance": round(opener_variance, 3),
        "avg_word_length": round(avg_word_len, 2),
        "pos_bigram_diversity": round(pos_bigram_diversity, 3),
        "conjunction_density": round(conjunction_density, 4),
        "stylometric_signal": round(stylometric_signal, 3)
    }


def _empty_stylometric() -> dict:
    return {
        "noun_pronoun_ratio": 0.0,
        "function_word_diversity": 0.5,
        "sentence_opener_variance": 1.0,
        "avg_word_length": 4.0,
        "pos_bigram_diversity": 1.0,
        "conjunction_density": 0.03,
        "stylometric_signal": 0.5
    }


# ─── Main Scoring ─────────────────────────────────────────────────────────────

def detect_ai(text: str, use_perplexity: bool = True) -> dict:
    """
    Compute combined AI detection score.
    Returns dict with score, confidence, features, flags, and verdict.
    """
    text = text.strip()
    if not text:
        return _empty_result()

    # Perplexity (GPT-2)
    if use_perplexity:
        perplexity = compute_perplexity(text)
    else:
        perplexity = _compute_perplexity_fallback(text)

    # Burstiness
    burstiness = compute_burstiness(text)

    # Stylometric
    stylometric = compute_stylometric(text)

    # Normalize signals to 0-1 (1 = AI)
    # Perplexity: <15 = very AI, >100 = very human
    if perplexity < 15:
        perp_signal = 1.0
    elif perplexity > 100:
        perp_signal = 0.0
    else:
        perp_signal = 1.0 - (perplexity - 15) / 85

    # Burstiness: <0.3 = very AI, >1.0 = very human
    if burstiness < 0.3:
        burst_signal = 1.0
    elif burstiness > 1.0:
        burst_signal = 0.0
    else:
        burst_signal = 1.0 - (burstiness - 0.3) / 0.7

    # Weighted combination
    ai_score = (
        0.40 * perp_signal +
        0.25 * burst_signal +
        0.35 * stylometric["stylometric_signal"]
    ) * 100

    # Confidence based on text length
    word_count = len(text.split())
    sentence_count = len([s for s in re.split(r'[.!?]+', text) if s.strip()])
    if word_count < 50:
        confidence = "LOW"
    elif word_count < 150:
        confidence = "MEDIUM"
    else:
        confidence = "HIGH"

    # Flags for explanation
    flags = []
    if perp_signal > 0.7:
        flags.append("low_perplexity")
    if burst_signal > 0.7:
        flags.append("low_burstiness")
    if stylometric["function_word_diversity"] < 0.38:
        flags.append("low_function_word_diversity")
    if stylometric["sentence_opener_variance"] < 0.70:
        flags.append("uniform_sentence_openers")
    if stylometric["avg_word_length"] > 4.4:
        flags.append("high_word_length")
    if stylometric["conjunction_density"] > 0.045:
        flags.append("overused_connectors")
    if stylometric["noun_pronoun_ratio"] > 0.72:
        flags.append("noun_heavy")

    # Verdict
    if ai_score < 30:
        verdict = "LIKELY HUMAN"
    elif ai_score < 55:
        verdict = "UNCERTAIN"
    else:
        verdict = "LIKELY AI"

    return {
        "ai_percentage": round(ai_score, 1),
        "confidence": confidence,
        "verdict": verdict,
        "features": {
            "perplexity": round(perplexity, 1),
            "perplexity_signal": round(perp_signal, 3),
            "burstiness": round(burstiness, 3),
            "burstiness_signal": round(burst_signal, 3),
            **stylometric
        },
        "flags": flags,
        "word_count": word_count,
        "sentence_count": sentence_count
    }


def _empty_result() -> dict:
    return {
        "ai_percentage": 50.0,
        "confidence": "LOW",
        "verdict": "UNCERTAIN",
        "features": {"perplexity": 50.0, "perplexity_signal": 0.5,
                     "burstiness": 0.5, "burstiness_signal": 0.5},
        "flags": ["text_too_short"],
        "word_count": 0,
        "sentence_count": 0
    }


# ─── Output Formatters ─────────────────────────────────────────────────────────

def format_human(result: dict) -> str:
    p = result["features"]
    score = result["ai_percentage"]
    flag_labels = {
        "low_perplexity": "Low perplexity — text is highly predictable (AI signal)",
        "low_burstiness": "Uniform sentence structure (AI signal)",
        "low_function_word_diversity": "Low function-word diversity — repetitive structure",
        "uniform_sentence_openers": "Same sentence starters repeatedly — robotic pattern",
        "high_word_length": "Long average word length — formal/AI typical",
        "overused_connectors": "Overuses connectors (furthermore, moreover) — AI pattern",
        "noun_heavy": "Noun-heavy writing — AI signal",
        "text_too_short": "Text too short for reliable detection",
    }

    emoji = "✅" if score < 30 else "⚠️" if score < 55 else "🔴"
    verdict_label = f"{emoji} {result['verdict']}"

    lines = [
        f"{verdict_label} — AI Score: {score}% | Confidence: {result['confidence']}",
        f"",
        f"Perplexity:  {p['perplexity']:>6.1f}  [{_bar(p['perplexity_signal'])}]  ({'AI' if p['perplexity_signal'] > 0.5 else 'HUMAN'})",
        f"Burstiness:  {p['burstiness']:>6.3f}  [{_bar(p['burstiness_signal'])}]  ({'AI' if p['burstiness_signal'] > 0.5 else 'HUMAN'})",
        f"Stylometric: {p['stylometric_signal']*100:>5.1f}%  [{_bar(p['stylometric_signal'])}]  ({'AI' if p['stylometric_signal'] > 0.5 else 'HUMAN'})",
        f"",
        f"Stylometric breakdown:",
        f"  noun/pronoun ratio:     {p['noun_pronoun_ratio']:.3f}  (AI >0.72, human ~0.5)",
        f"  function-word diversity: {p['function_word_diversity']:.3f}  (AI <0.38, human >0.45)",
        f"  sentence opener var:     {p['sentence_opener_variance']:.3f}  (AI <0.70, human >0.80)",
        f"  avg word length:         {p['avg_word_length']:.2f}  (AI >4.4, human ~3.8)",
        f"  POS bigram diversity:    {p['pos_bigram_diversity']:.3f}  (AI <0.68, human >0.75)",
        f"  conjunction density:     {p['conjunction_density']:.4f}  (AI >0.045, human <0.035)",
        f"",
        f"Text stats: {result['word_count']} words, {result['sentence_count']} sentences",
    ]

    if result["flags"]:
        lines.append("")
        lines.append("Flags:")
        for flag in result["flags"]:
            label = flag_labels.get(flag, flag)
            lines.append(f"  • {label}")

    lines.append("")
    lines.append(_suggestions(result))

    return "\n".join(lines)


def _bar(value: float, width: int = 20) -> str:
    filled = int(value * width)
    return "█" * filled + "░" * (width - filled)


def _suggestions(result: dict) -> str:
    score = result["ai_percentage"]
    if score < 30:
        return "✅ Score is low — text reads human. Safe to post."
    elif score < 55:
        return "⚠️ Score is uncertain — review flags above before posting."
    else:
        tips = [
            "🔧 To lower the AI score:",
            "  • Add sentence length variation (mix short + long)",
            "  • Use more first-person pronouns (I, we, you)",
            "  • Include a specific story or example",
            "  • Break formal paragraph patterns",
            "  • Remove overused connectors (furthermore, moreover)",
            "  • Add a personal opinion or offbeat comment",
        ]
        return "\n".join(tips)


# ─── CLI ──────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="AI Text Detection")
    parser.add_argument("text", nargs="?", help="Text to check")
    parser.add_argument("--file", help="Read from file")
    parser.add_argument("--json", action="store_true", help="JSON output")
    parser.add_argument("--no-perplexity", action="store_true", help="Skip perplexity (no GPT-2)")
    args = parser.parse_args()

    if args.file:
        try:
            with open(args.file) as f:
                text = f.read()
        except Exception as e:
            print(f"Error reading file: {e}", file=sys.stderr)
            sys.exit(1)
    elif args.text:
        text = args.text
    elif not sys.stdin.isatty():
        text = sys.stdin.read()
    else:
        parser.print_help()
        sys.exit(1)

    result = detect_ai(text, use_perplexity=not args.no_perplexity)

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(format_human(result))


if __name__ == "__main__":
    main()
