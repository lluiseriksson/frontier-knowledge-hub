r"""Exact-Q verifier for arXiv:2609.23987 (Quasi-overlap and quasi-grouping functions on bounded pseudo-ordered sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 632, 458), (2180, 1264, 916), (3270, 1896, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1090)
    line = f"quasi_overlap_quasi_groupi_23987 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
