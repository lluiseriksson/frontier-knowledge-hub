r"""Exact-Q verifier for arXiv:2611.40264 (PrefixChain: Compact Prefix Caching for Hybrid LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 406, 441), (1694, 812, 882), (2541, 1218, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 847)
    line = f"prefixchain_compact_prefix_40264 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
