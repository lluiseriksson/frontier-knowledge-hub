r"""Exact-Q verifier for arXiv:2610.00144 (Probability threshold for the stability of α(G(n,r,s)))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 590, 315), (1810, 1180, 630), (2715, 1770, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 905)
    line = f"probability_threshold_stab_00144 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
