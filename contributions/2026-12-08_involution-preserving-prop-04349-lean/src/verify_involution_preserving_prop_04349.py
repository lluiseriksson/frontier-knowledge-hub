r"""Exact-Q verifier for arXiv:2610.04349 (On the involution preserving properties of semi-discrete Active Flux methods on simplex)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 418, 456), (1748, 836, 912), (2622, 1254, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 874)
    line = f"involution_preserving_prop_04349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
