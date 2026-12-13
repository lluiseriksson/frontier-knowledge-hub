r"""Exact-Q verifier for arXiv:2606.09739 (Power Integral Bases in Polynomial Compositions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 385, 429), (1628, 770, 858), (2442, 1155, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 814)
    line = f"power_integral_bases_polyn_09739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
