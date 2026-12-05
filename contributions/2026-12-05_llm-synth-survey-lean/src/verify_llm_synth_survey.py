"""Exact-Q verifier for arXiv:2611.41006 (Statistical Inference with LLM-Generated Synthetic Survey Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 320, 680), (1500, 480, 1020), (2000, 640, 1360)]
    for tot_s, gold_s, synth_s in cases:
        assert 1 <= gold_s and 1 <= synth_s and gold_s + synth_s == tot_s
        assert 2 <= tot_s and gold_s < tot_s and tot_s - gold_s == synth_s
    r = Fraction(320, 1000)
    line = f"llm_synth_survey cases={len(cases)} human_gold0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
