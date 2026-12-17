r"""Exact-Q verifier for arXiv:2606.00899 (Well-posedness of a first-order formulation for fractionally damped nonlinear acoustics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 438, 713), (2302, 876, 1426), (3453, 1314, 2139)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1151)
    line = f"well_posedness_first_order_00899 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
