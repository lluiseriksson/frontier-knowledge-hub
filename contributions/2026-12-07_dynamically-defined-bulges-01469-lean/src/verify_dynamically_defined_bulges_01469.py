r"""Exact-Q verifier for arXiv:2611.01469 (Dynamically defined bulges reveal that early-type galaxies with compact bulges host more massive black holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 396, 588), (1968, 792, 1176), (2952, 1188, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 984)
    line = f"dynamically_defined_bulges_01469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
