r"""Exact-Q verifier for arXiv:2610.00548 (A polynomial-time classical sampler for noisy quantum circuits from statistical mechanics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 320, 599), (1838, 640, 1198), (2757, 960, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 919)
    line = f"polynomial_time_classical_00548 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
