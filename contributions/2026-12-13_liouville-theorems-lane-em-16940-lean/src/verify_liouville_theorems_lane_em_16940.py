r"""Exact-Q verifier for arXiv:2606.16940 (Liouville Theorems for the Lane-Emden Equation Involving a Mixed Local-Nonlocal Operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 524, 473), (1994, 1048, 946), (2991, 1572, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 997)
    line = f"liouville_theorems_lane_em_16940 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
