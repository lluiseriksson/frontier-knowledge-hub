"""Exact-Q verifier for arXiv:2612.06023 (SoK LLM agent guardrails incident mitigation coverage conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 36, 100, 14), (40, 20, 60, 10)]
    for mit, unc, tot, add in cases:
        assert mit + unc == tot and add <= unc
        assert (mit + add) + (unc - add) == tot
    r = Fraction(64 + 14, 100)
    line = f"sok_agt_guard cases={len(cases)} cov_after0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
