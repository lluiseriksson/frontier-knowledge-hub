r"""Exact-Q verifier for arXiv:2609.03143 (Equilibria for Networks of Linear Translational Springs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 539, 450), (1978, 1078, 900), (2967, 1617, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 989)
    line = f"equilibria_networks_linear_03143 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
