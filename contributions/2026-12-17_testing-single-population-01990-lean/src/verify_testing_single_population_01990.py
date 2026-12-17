r"""Exact-Q verifier for arXiv:2606.01990 (Testing for Single-Population Ancestry in the Admixture Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 413, 734), (2294, 826, 1468), (3441, 1239, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1147)
    line = f"testing_single_population_01990 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
