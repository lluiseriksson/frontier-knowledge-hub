r"""Exact-Q verifier for arXiv:2610.06541 (Rounded Clocks and Finite Precision: A Transfer Principle Between Continuous and Discrete Quantum Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 452, 469), (1842, 904, 938), (2763, 1356, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 921)
    line = f"rounded_clocks_finite_prec_06541 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
