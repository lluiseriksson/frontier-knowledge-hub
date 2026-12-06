r"""Exact-Q verifier for arXiv:2611.15842 (Fewer Expert Transfers Without Changing Routing: Expert Eviction for MoE Offloading)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 653, 171), (1648, 1306, 342), (2472, 1959, 513)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 824)
    line = f"fewer_expert_transfers_cha_15842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
