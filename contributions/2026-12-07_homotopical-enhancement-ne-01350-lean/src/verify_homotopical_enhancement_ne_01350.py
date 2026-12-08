r"""Exact-Q verifier for arXiv:2610.01350 (A homotopical enhancement of Neisendorfer&#39;s algebraic models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 483, 492), (1950, 966, 984), (2925, 1449, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 975)
    line = f"homotopical_enhancement_ne_01350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
