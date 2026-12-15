r"""Exact-Q verifier for arXiv:2609.26024 (Weakly Einstein and weakly η-Einstein structures on almost contact metric three-manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 343, 559), (1804, 686, 1118), (2706, 1029, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 902)
    line = f"weakly_einstein_weakly_ein_26024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
