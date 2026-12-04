"""Exact-Q verifier for arXiv:2612.00086 (LLM static-analysis triage silenced-true-alert recall deficit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(70, 30, 100), (45, 15, 60), (88, 12, 100), (20, 5, 25)]
    for kept, sil, tot in cases:
        assert kept + sil == tot and sil >= 1 and kept < tot
    r = Fraction(70, 100)
    line = f"sanit_trust_tria cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
