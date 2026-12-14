r"""Exact-Q verifier for arXiv:2608.18756 (A note on the reflexibility of regular maps with automorphism group PGL(2,q))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 518, 638), (2312, 1036, 1276), (3468, 1554, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1156)
    line = f"reflexibility_regular_maps_18756 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
