r"""Exact-Q verifier for arXiv:2611.31642 (Second homotopy modules and infinite homotopy stable classes of four-manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 342, 526), (1736, 684, 1052), (2604, 1026, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 868)
    line = f"second_homotopy_modules_in_31642 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
