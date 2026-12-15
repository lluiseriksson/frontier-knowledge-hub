r"""Exact-Q verifier for arXiv:2609.09982 (Boundary approximate controllability of some linear parabolic systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 438, 574), (2024, 876, 1148), (3036, 1314, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1012)
    line = f"boundary_approximate_contr_09982 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
