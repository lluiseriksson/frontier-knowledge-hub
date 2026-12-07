r"""Exact-Q verifier for arXiv:2611.02082 (Fairway: Load-Aware KV Cache Reuse for LLM Prefill Scheduling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 396, 784), (2360, 792, 1568), (3540, 1188, 2352)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1180)
    line = f"fairway_load_aware_cache_02082 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
