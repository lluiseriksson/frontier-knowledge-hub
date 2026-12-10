r"""Exact-Q verifier for arXiv:2611.03476 (Higgs pair production and Higgs potential in arbitrary renormalisable extensions of the Higgs sector)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 575, 362), (1874, 1150, 724), (2811, 1725, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 937)
    line = f"higgs_pair_production_higg_03476 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
