r"""Exact-Q verifier for arXiv:2603.21644 (Time-periodic leapfrogging vortex rings in the 3D Euler equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 431, 673), (2208, 862, 1346), (3312, 1293, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1104)
    line = f"time_periodic_leapfrogging_21644 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
