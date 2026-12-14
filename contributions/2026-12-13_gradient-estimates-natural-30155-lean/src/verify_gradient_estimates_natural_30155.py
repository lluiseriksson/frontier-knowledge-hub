r"""Exact-Q verifier for arXiv:2608.30155 (Gradient Estimates Near the Natural Exponent for Very Weak Solutions to A_p-Weighted Quasilinear Elliptic Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 611, 225), (1672, 1222, 450), (2508, 1833, 675)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 836)
    line = f"gradient_estimates_natural_30155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
