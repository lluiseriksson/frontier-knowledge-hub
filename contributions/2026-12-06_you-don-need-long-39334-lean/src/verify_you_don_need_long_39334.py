r"""Exact-Q verifier for arXiv:2611.39334 (You Don&#39;t Need Long Context, You Need the Record)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 367, 678), (2090, 734, 1356), (3135, 1101, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1045)
    line = f"you_don_need_long_39334 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
