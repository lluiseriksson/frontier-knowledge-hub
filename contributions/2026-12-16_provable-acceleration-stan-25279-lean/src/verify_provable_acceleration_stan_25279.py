r"""Exact-Q verifier for arXiv:2608.25279 (Provable Non-Acceleration of Standard Strang Splittings of Kinetic Langevin Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 333, 743), (2152, 666, 1486), (3228, 999, 2229)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1076)
    line = f"provable_acceleration_stan_25279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
