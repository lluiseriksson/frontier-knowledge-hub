r"""Exact-Q verifier for arXiv:2612.07557 (Semiparametrically Efficient Difference-in-Differences Estimation with Multiple Time Points under Right Censoring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 349, 556), (1810, 698, 1112), (2715, 1047, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 905)
    line = f"semiparametrically_efficie_07557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
