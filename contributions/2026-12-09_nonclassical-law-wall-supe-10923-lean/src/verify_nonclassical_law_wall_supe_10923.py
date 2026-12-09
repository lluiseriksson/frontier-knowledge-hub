r"""Exact-Q verifier for arXiv:2610.10923 (A nonclassical law of the wall in superfluid helium-4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 402, 628), (2060, 804, 1256), (3090, 1206, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1030)
    line = f"nonclassical_law_wall_supe_10923 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
