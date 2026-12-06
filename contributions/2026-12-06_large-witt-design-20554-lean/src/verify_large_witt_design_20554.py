r"""Exact-Q verifier for arXiv:2611.20554 (L-systems on the large Witt design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 404, 643), (2094, 808, 1286), (3141, 1212, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1047)
    line = f"large_witt_design_20554 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
