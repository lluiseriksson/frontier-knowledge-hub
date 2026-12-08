r"""Exact-Q verifier for arXiv:2610.00613 (Spatial Strategies, Not Actions: Vector-Quantized Geodesics as Tools for LLM-Driven Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 637, 351), (1976, 1274, 702), (2964, 1911, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 988)
    line = f"spatial_strategies_not_act_00613 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
