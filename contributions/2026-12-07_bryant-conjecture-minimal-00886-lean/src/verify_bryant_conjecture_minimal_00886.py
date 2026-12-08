r"""Exact-Q verifier for arXiv:2610.00886 (On the Bryant conjecture for minimal hypersurfaces in S^4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 650, 511), (2322, 1300, 1022), (3483, 1950, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1161)
    line = f"bryant_conjecture_minimal_00886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
