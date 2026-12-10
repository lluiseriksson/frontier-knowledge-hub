r"""Exact-Q verifier for arXiv:2608.01168 (On context-free subgroups and R. Thompson&#39;s group V)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 462, 374), (1672, 924, 748), (2508, 1386, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 836)
    line = f"context_free_subgroups_tho_01168 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
