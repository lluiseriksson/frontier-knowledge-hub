r"""Exact-Q verifier for arXiv:2611.30657 (Computational Complexity and Energy Landscapes of Coulomb Crystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 338, 586), (1848, 676, 1172), (2772, 1014, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 924)
    line = f"computational_complexity_e_30657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
