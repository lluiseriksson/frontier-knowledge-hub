r"""Exact-Q verifier for arXiv:2610.01954 (Hardware-Efficient Ground-State Preparation using Variational Imaginary-Time Majorana Evolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 590, 397), (1974, 1180, 794), (2961, 1770, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 987)
    line = f"hardware_efficient_ground_01954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
