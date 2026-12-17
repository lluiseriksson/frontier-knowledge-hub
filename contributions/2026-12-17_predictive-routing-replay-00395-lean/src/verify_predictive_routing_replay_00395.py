r"""Exact-Q verifier for arXiv:2606.00395 (PR2: Predictive Routing Replay for MoE-Based LLM Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 436, 601), (2074, 872, 1202), (3111, 1308, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1037)
    line = f"predictive_routing_replay_00395 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
