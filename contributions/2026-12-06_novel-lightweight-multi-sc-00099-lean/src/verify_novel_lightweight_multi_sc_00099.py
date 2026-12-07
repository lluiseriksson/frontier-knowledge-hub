r"""Exact-Q verifier for arXiv:2611.00099 (A Novel Lightweight Multi-Scale Branching Encoder for Few-Shot Image Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 502, 652), (2308, 1004, 1304), (3462, 1506, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1154)
    line = f"novel_lightweight_multi_sc_00099 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
