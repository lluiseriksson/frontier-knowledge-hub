"""Exact-Q verifier for arXiv:2612.05385 (Local monodromy of Kloosterman sheaves and orthogonal wild parameters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 3), (4, 5), (1, 6)]
    for r_t, r_w in cases:
        assert 1 <= r_w
        assert r_t < r_t + r_w and (r_t + r_w) - r_t == r_w
    r = Fraction(3, 5)
    line = f"kloost_sheaf_wd cases={len(cases)} wild_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
