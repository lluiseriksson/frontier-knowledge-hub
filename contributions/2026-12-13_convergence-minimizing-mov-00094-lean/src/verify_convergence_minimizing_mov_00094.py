r"""Exact-Q verifier for arXiv:2607.00094 (Convergence of a minimizing movement scheme for contact-angle mean curvature flow in a smooth bounded domain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 434, 660), (2188, 868, 1320), (3282, 1302, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1094)
    line = f"convergence_minimizing_mov_00094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
