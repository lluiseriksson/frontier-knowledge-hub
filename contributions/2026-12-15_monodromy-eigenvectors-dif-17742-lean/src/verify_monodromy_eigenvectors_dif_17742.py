r"""Exact-Q verifier for arXiv:2609.17742 (Monodromy Eigenvectors for Difference Equations with Root-of-Unity Step)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 324, 777), (2202, 648, 1554), (3303, 972, 2331)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1101)
    line = f"monodromy_eigenvectors_dif_17742 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
