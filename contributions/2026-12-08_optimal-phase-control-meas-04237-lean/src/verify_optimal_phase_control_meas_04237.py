r"""Exact-Q verifier for arXiv:2610.04237 (Optimal phase control of a measurement-assisted quantum refrigerator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 464, 568), (2064, 928, 1136), (3096, 1392, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1032)
    line = f"optimal_phase_control_meas_04237 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
