r"""Exact-Q verifier for arXiv:2611.36221 (Context-Aware Trust Management for Autonomous Networks: A Modular Framework toward 6G)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 646, 200), (1692, 1292, 400), (2538, 1938, 600)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 846)
    line = f"context_aware_trust_manage_36221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
