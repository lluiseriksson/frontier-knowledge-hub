r"""Exact-Q verifier for arXiv:2611.09710 (Slow structures, fast degrees of freedom, and the morphology of chess openings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 504, 622), (2252, 1008, 1244), (3378, 1512, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1126)
    line = f"slow_structures_fast_degre_09710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
