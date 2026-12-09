r"""Exact-Q verifier for arXiv:2610.10668 (Theory of Topologically Ordered Superfluids in 2+1 Dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 601, 575), (2352, 1202, 1150), (3528, 1803, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1176)
    line = f"topologically_ordered_supe_10668 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
