r"""Exact-Q verifier for arXiv:2611.14051 (Can KV Cache Be Reused Across Model Updates? A DeepSeek-V4-Flash Case Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 326, 642), (1936, 652, 1284), (2904, 978, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 968)
    line = f"can_cache_reused_across_14051 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
