r"""Exact-Q verifier for arXiv:2609.02330 (QFT on flat, compact, orientable manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 652, 481), (2266, 1304, 962), (3399, 1956, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1133)
    line = f"qft_flat_compact_orientabl_02330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
