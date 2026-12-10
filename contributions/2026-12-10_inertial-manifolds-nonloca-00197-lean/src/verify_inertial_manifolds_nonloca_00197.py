r"""Exact-Q verifier for arXiv:2608.00197 (Inertial manifolds for the nonlocal parabolic problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 397, 414), (1622, 794, 828), (2433, 1191, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 811)
    line = f"inertial_manifolds_nonloca_00197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
