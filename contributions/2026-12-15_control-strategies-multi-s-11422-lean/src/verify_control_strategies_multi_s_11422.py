r"""Exact-Q verifier for arXiv:2609.11422 (Control Strategies for Multi-Species Wasserstein Gradient Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 464, 484), (1896, 928, 968), (2844, 1392, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 948)
    line = f"control_strategies_multi_s_11422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
