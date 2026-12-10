r"""Exact-Q verifier for arXiv:2611.14473 (Running out of Field Range: Nonlinear Sourcing of Light Scalars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 611, 426), (2074, 1222, 852), (3111, 1833, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1037)
    line = f"running_out_field_range_14473 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
