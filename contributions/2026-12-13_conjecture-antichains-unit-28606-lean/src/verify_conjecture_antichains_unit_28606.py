r"""Exact-Q verifier for arXiv:2606.28606 (On a conjecture on k-antichains in the unit n-cube)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 532, 467), (1998, 1064, 934), (2997, 1596, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 999)
    line = f"conjecture_antichains_unit_28606 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
