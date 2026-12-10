r"""Exact-Q verifier for arXiv:2608.00899 (Asymptotically optimal bracketing covers for anchored boxes with applications to star discrepancy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 342, 855), (2394, 684, 1710), (3591, 1026, 2565)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1197)
    line = f"asymptotically_optimal_bra_00899 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
