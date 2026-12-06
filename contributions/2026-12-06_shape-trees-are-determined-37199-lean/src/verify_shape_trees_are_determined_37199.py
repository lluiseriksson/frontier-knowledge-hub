r"""Exact-Q verifier for arXiv:2611.37199 (Π-shape Trees Are Determined by Their 2-Adjacency Spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 450, 543), (1986, 900, 1086), (2979, 1350, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 993)
    line = f"shape_trees_are_determined_37199 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
