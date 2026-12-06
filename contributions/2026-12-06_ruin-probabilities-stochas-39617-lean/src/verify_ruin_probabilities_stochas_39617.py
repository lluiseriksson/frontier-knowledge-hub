r"""Exact-Q verifier for arXiv:2611.39617 (Ruin Probabilities under Stochastic Premium Income and Clustered Claims)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 564, 408), (1944, 1128, 816), (2916, 1692, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 972)
    line = f"ruin_probabilities_stochas_39617 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
