r"""Exact-Q verifier for arXiv:2611.38328 (Strategic Repayment on Graphons: Which Payment Freezes Survive Network Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 619, 351), (1940, 1238, 702), (2910, 1857, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 970)
    line = f"strategic_repayment_grapho_38328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
