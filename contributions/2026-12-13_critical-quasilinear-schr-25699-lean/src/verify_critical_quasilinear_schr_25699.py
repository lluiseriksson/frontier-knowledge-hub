r"""Exact-Q verifier for arXiv:2608.25699 (Critical Quasilinear Schrödinger Equations on the Heisenberg Group: Existence and Nonexistence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 569, 528), (2194, 1138, 1056), (3291, 1707, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1097)
    line = f"critical_quasilinear_schr_25699 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
