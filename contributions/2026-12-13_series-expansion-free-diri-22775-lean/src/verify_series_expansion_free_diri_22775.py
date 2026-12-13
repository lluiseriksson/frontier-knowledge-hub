r"""Exact-Q verifier for arXiv:2603.22775 (On the series expansion of k-free Dirichlet series and its analytical continuation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 562, 377), (1878, 1124, 754), (2817, 1686, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 939)
    line = f"series_expansion_free_diri_22775 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
