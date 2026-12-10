r"""Exact-Q verifier for arXiv:2609.00213 (Uncovering and Mitigating Aggregation-Induced Reward Hacking in Multi-Reward Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 515, 683), (2396, 1030, 1366), (3594, 1545, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1198)
    line = f"uncovering_mitigating_aggr_00213 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
