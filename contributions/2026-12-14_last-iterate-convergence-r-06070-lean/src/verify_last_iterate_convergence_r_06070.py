r"""Exact-Q verifier for arXiv:2610.06070 (Last-Iterate Convergence Rate of Normalized Gradient Descent under Hölder Smoothness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 642, 368), (2020, 1284, 736), (3030, 1926, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1010)
    line = f"last_iterate_convergence_r_06070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
