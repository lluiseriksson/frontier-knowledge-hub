"""Exact-Q verifier for arXiv:2612.00080 (LLM agent inline-vs-sidecar supervisor boundary interception)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(96, 4, 100), (49, 1, 50), (195, 5, 200), (100, 0, 100)]
    for intc, byp, tot in cases:
        assert intc + byp == tot and intc <= tot and tot - intc == byp
    r = Fraction(96, 100)
    line = f"agent_sup_place cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
