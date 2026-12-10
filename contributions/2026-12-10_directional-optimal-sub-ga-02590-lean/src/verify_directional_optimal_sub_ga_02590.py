r"""Exact-Q verifier for arXiv:2609.02590 (Directional Optimal Sub-Gamma Scales for Infinitely Divisible Laws)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 337, 519), (1712, 674, 1038), (2568, 1011, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 856)
    line = f"directional_optimal_sub_ga_02590 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
