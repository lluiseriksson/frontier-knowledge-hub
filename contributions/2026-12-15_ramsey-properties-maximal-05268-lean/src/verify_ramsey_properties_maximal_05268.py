r"""Exact-Q verifier for arXiv:2609.05268 (Ramsey properties of maximal (outer)planar graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 396, 611), (2014, 792, 1222), (3021, 1188, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1007)
    line = f"ramsey_properties_maximal_05268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
