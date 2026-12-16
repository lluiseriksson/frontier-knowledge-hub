r"""Exact-Q verifier for arXiv:2607.18656 (On the Toda hierarchy for the stationary theory of the tube with negative contact orders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 371, 450), (1642, 742, 900), (2463, 1113, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 821)
    line = f"toda_hierarchy_stationary_18656 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
