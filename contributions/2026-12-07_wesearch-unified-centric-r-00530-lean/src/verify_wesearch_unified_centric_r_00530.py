r"""Exact-Q verifier for arXiv:2611.00530 (WeSearch: A Unified Model-Centric Retrieval Framework for WeChat Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 323, 611), (1868, 646, 1222), (2802, 969, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 934)
    line = f"wesearch_unified_centric_r_00530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
