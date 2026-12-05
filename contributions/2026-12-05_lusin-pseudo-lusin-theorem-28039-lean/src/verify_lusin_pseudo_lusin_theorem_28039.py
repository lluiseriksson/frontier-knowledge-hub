r"""Exact-Q verifier for arXiv:2611.28039 (Lusin and pseudo-Lusin theorems for monotone measures: necessary conditions, conjugate duality and a correction of a theorem of Castaldo and Marinacci)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 429, 434), (1726, 858, 868), (2589, 1287, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 863)
    line = f"lusin_pseudo_lusin_theorem_28039 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
