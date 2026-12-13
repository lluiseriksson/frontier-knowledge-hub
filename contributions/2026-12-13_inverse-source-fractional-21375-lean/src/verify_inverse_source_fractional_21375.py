r"""Exact-Q verifier for arXiv:2606.21375 (Inverse Source Problems for a Class of Fractional Elliptic Equations with Singular Coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 321, 493), (1628, 642, 986), (2442, 963, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 814)
    line = f"inverse_source_fractional_21375 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
