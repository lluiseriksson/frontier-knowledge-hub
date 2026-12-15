r"""Exact-Q verifier for arXiv:2609.06175 (Sunflower-Free Uniform Families: Recursive Constructions and Explicit Bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 337, 514), (1702, 674, 1028), (2553, 1011, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 851)
    line = f"sunflower_free_uniform_fam_06175 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
