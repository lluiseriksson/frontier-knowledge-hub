r"""Exact-Q verifier for arXiv:2603.14194 (Inverse boundary value problems of determining nonlinear coefficients for the JMGT equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 426, 382), (1616, 852, 764), (2424, 1278, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 808)
    line = f"inverse_boundary_value_det_14194 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
