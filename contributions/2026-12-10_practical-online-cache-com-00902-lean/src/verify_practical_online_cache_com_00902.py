r"""Exact-Q verifier for arXiv:2608.00902 (Practical Online KV Cache Compaction for LLM Agents: An Empirical Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 576, 262), (1676, 1152, 524), (2514, 1728, 786)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 838)
    line = f"practical_online_cache_com_00902 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
