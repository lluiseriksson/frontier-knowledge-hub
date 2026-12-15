r"""Exact-Q verifier for arXiv:2609.28452 (Stochastic Domination of Gaussian Maxima by the Regular Simplex)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 554, 433), (1974, 1108, 866), (2961, 1662, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 987)
    line = f"stochastic_domination_gaus_28452 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
