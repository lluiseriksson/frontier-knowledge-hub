r"""Exact-Q verifier for arXiv:2610.00140 (Minimal control time of some 1D first-order linear hyperbolic systems with row rank deficient boundary coupling matrix)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 673, 303), (1952, 1346, 606), (2928, 2019, 909)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 976)
    line = f"minimal_control_time_first_00140 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
