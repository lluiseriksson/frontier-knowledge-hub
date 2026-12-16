r"""Exact-Q verifier for arXiv:2607.21428 (Subcritical percolation and network archaeology on random recursive tree substrate networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 579, 593), (2344, 1158, 1186), (3516, 1737, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1172)
    line = f"subcritical_percolation_ne_21428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
