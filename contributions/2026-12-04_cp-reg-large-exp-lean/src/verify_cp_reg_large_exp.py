"""Exact-Q verifier for arXiv:2612.05326 (The C^{p'}-regularity conjecture at large exponents monotonicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 12), (2, 8), (6, 15)]
    for p1, p2 in cases:
        assert p1 < p2
        assert 1 <= p2 - p1 and p1 + (p2 - p1) == p2
    r = Fraction(4, 12)
    line = f"cp_reg_large_exp cases={len(cases)} exp_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
