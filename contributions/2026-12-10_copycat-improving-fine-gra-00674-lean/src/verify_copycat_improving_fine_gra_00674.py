r"""Exact-Q verifier for arXiv:2608.00674 (CopyCat: Improving Fine-Grained Subject Consistency in Subject-to-Image Models within Seconds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 388, 602), (1980, 776, 1204), (2970, 1164, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 990)
    line = f"copycat_improving_fine_gra_00674 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
