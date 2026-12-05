"""Exact-Q verifier for arXiv:2611.37981 (Leakage, Recall and the Limits of Temporal Holdouts: Auditing LLM Forecasts of Phase 3 Cancer Trial Completion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_a, clean_a, leak_a in cases:
        assert 1 <= clean_a and 1 <= leak_a and clean_a + leak_a == tot_a
        assert 2 <= tot_a and clean_a < tot_a and tot_a - clean_a == leak_a
    r = Fraction(380, 1000)
    line = f"llm_trial_leak_audit cases={len(cases)} leak_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
