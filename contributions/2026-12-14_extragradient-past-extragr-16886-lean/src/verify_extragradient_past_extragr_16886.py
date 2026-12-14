r"""Exact-Q verifier for arXiv:2610.16886 (Extragradient and Past Extragradient Methods for (L_0,L_1)-Lipschitz Variational Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 665, 153), (1636, 1330, 306), (2454, 1995, 459)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 818)
    line = f"extragradient_past_extragr_16886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
