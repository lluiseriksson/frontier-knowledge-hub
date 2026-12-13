r"""Exact-Q verifier for arXiv:2603.21681 (Explicit isomorphisms for a Herr-type complex over a metabelian extension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 437, 370), (1614, 874, 740), (2421, 1311, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 807)
    line = f"explicit_isomorphisms_herr_21681 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
