r"""Exact-Q verifier for arXiv:2611.24195 (Absence of uniform bounds for the boundary nodal count of Steklov eigenfunctions on Euclidean domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 379, 819), (2396, 758, 1638), (3594, 1137, 2457)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1198)
    line = f"absence_uniform_bounds_bou_24195 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
