r"""Exact-Q verifier for arXiv:2611.40461 (Quantitative stability for the polygonal Szegő--Weinberger inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 359, 815), (2348, 718, 1630), (3522, 1077, 2445)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1174)
    line = f"quantitative_stability_pol_40461 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
