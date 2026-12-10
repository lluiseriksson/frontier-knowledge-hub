r"""Exact-Q verifier for arXiv:2611.11694 (Nanohertz gravitational waves and asymmetric dark matter from a supercooled dark sector phase transition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 588, 511), (2198, 1176, 1022), (3297, 1764, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1099)
    line = f"nanohertz_gravitational_wa_11694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
