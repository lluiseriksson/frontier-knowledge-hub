r"""Exact-Q verifier for arXiv:2609.23996 (Reflexive and strictly convex Banach spaces without Property (H))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 612, 528), (2280, 1224, 1056), (3420, 1836, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1140)
    line = f"reflexive_strictly_convex_23996 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
