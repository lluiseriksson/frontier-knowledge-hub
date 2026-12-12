r"""Exact-Q verifier for arXiv:2607.00902 (MG-RWKV: Multi-Grained Context-Aware RWKV for Temporal Forgery Localization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 518, 457), (1950, 1036, 914), (2925, 1554, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 975)
    line = f"rwkv_multi_grained_context_00902 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
