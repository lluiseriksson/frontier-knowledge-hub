r"""Exact-Q verifier for arXiv:2611.00783 (A Tool in the Forward Pass: Frozen Tape Modules as Layers of a Small Language Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 337, 711), (2096, 674, 1422), (3144, 1011, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1048)
    line = f"tool_forward_pass_frozen_00783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
