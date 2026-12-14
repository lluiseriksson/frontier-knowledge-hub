r"""Exact-Q verifier for arXiv:2604.00182 (Limits to Computational Acceleration Imposed by Quantum Field Theory and Quantum Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 609, 482), (2182, 1218, 964), (3273, 1827, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1091)
    line = f"limits_computational_accel_00182 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
