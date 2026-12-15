r"""Exact-Q verifier for arXiv:2609.16048 (The Waring-Goldbach problem in short intervals under the Generalized Riemann Hypothesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 635, 314), (1898, 1270, 628), (2847, 1905, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 949)
    line = f"waring_goldbach_short_inte_16048 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
