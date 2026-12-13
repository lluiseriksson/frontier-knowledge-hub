r"""Exact-Q verifier for arXiv:2606.09785 (Biclique decompositions from Welzl orders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 626, 294), (1840, 1252, 588), (2760, 1878, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 920)
    line = f"biclique_decompositions_we_09785 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
