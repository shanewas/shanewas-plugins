#!/usr/bin/env python3
"""
Quick test for AI detection on known human vs AI text.
"""

AI_TEXT = """
Artificial intelligence has emerged as one of the most transformative technologies of our era. 
Machine learning algorithms have demonstrated remarkable capabilities across various domains, 
from natural language processing to computer vision and autonomous decision-making systems. 
Furthermore, the integration of AI into business operations has led to unprecedented efficiency 
gains and data-driven insights that were previously unattainable. Moreover, the continuous 
advancement in large language models has enabled organizations to automate complex cognitive 
tasks that traditionally required human expertise and manual intervention.
"""

HUMAN_TEXT = """
I tried that coffee place downtown last week. Honestly? It wasn't worth the wait. 
The barista seemed distracted, and my oat milk latte tasted more like dishwater. 
My friend said their matcha is decent though. Might give that a shot next time, 
or maybe just stick with my usual morning brew at home. 
Has anyone else been there? Curious if I just caught them on a bad day.
"""

AI_RESULT = {"score": None, "verdict": None}
HUMAN_RESULT = {"score": None, "verdict": None}

if __name__ == "__main__":
    import sys
    sys.path.insert(0, "/data/.openclaw/workspace/skills/ai-detection")
    from detect import detect_ai

    print("=== Testing AI-generated text ===")
    ai_result = detect_ai(AI_TEXT)
    print(f"Score: {ai_result['ai_percentage']}% | {ai_result['verdict']}")
    print(f"Flags: {ai_result['flags']}")

    print("\n=== Testing human-written text ===")
    human_result = detect_ai(HUMAN_TEXT)
    print(f"Score: {human_result['ai_percentage']}% | {human_result['verdict']}")
    print(f"Flags: {human_result['flags']}")

    print("\n=== LinkedIn post style test ===")
    linkedin_text = """
    The gap between "I know this" and "I actually do it" is where most of us get stuck.

    Most of us learn something new every week. New tool. New method. New shortcut.

    But a month later? We forget it ever happened.

    I used to blame my memory. Now I think it's something else.

    The real problem isn't learning. It's the gap between what you learn and what you actually change.

    Two things that helped me close that gap:

    1. Write it down where you'll see it again. Not in a folder. On your desk. Somewhere you'll actually notice.

    2. Pick ONE thing to change per week. Not five. Not ten. One.

    That's it.
    """
    result = detect_ai(linkedin_text)
    print(f"Score: {result['ai_percentage']}% | {result['verdict']} | Confidence: {result['confidence']}")
    print(f"Flags: {result['flags']}")
    print(f"Perplexity: {result['features']['perplexity']:.1f}")
    print(f"Burstiness: {result['features']['burstiness']:.3f}")
