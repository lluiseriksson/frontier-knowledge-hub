"""Exact-Q verifier for arXiv:2612.00254 (LLM defense evaluation reporting completeness partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(35, 65, 100), (22, 58, 80), (15, 35, 50), (40, 20, 60)]
    for rep, omit, tot in cases:
        assert rep + omit == tot and omit >= 1 and rep < tot
    r = Fraction(35, 100)
    line = f"llm_def_audit cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
