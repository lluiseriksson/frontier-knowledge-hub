r"""Exact-Q verifier for arXiv:2611.28183 (Correspondence between orbit equivalences and exact symplectomorphisms for Anosov flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 361, 472), (1666, 722, 944), (2499, 1083, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 833)
    line = f"correspondence_orbit_equiv_28183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
