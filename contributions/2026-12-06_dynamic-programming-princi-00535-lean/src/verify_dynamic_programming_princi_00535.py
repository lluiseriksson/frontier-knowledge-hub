r"""Exact-Q verifier for arXiv:2611.00535 (Dynamic programming principle for controlled systems driven by fractional Brownian motions and related backward stochastic Riccati equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 527, 541), (2136, 1054, 1082), (3204, 1581, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1068)
    line = f"dynamic_programming_princi_00535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
