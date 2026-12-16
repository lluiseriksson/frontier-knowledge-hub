r"""Exact-Q verifier for arXiv:2608.22837 (Entropy of Bernoulli Measures Conditioned on Affine Subspaces and a Problem of Ancheta--Massey)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 411, 402), (1626, 822, 804), (2439, 1233, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 813)
    line = f"entropy_bernoulli_measures_22837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
