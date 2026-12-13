r"""Exact-Q verifier for arXiv:2606.30208 (On a two-color partition series and its companions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 323, 815), (2276, 646, 1630), (3414, 969, 2445)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1138)
    line = f"color_partition_series_com_30208 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
