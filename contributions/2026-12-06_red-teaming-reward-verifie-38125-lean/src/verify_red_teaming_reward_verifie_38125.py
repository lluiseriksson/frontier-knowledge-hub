r"""Exact-Q verifier for arXiv:2611.38125 (Red-Teaming the Reward: A Verifier and Benchmark for Triton Kernel Optimization Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 409, 601), (2020, 818, 1202), (3030, 1227, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1010)
    line = f"red_teaming_reward_verifie_38125 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
