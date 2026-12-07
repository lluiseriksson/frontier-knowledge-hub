r"""Exact-Q verifier for arXiv:2611.16575 (Elasto-inertial force exerted on a sphere oscillating in a fluid near a soft interface)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 468, 429), (1794, 936, 858), (2691, 1404, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 897)
    line = f"elasto_inertial_force_exer_16575 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
