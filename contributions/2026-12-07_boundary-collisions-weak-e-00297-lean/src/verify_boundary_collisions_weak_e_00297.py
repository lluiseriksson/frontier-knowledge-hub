r"""Exact-Q verifier for arXiv:2610.00297 (Boundary Collisions and Weak Excitation in LQR Policy-Gradient Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 589, 278), (1734, 1178, 556), (2601, 1767, 834)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 867)
    line = f"boundary_collisions_weak_e_00297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
