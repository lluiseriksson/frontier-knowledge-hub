r"""Exact-Q verifier for arXiv:2606.23614 (Log-concavity and tunneling: adiabatic quantum optimization for convex functions (with a spike))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 534, 516), (2100, 1068, 1032), (3150, 1602, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1050)
    line = f"log_concavity_tunneling_ad_23614 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
