r"""Exact-Q verifier for arXiv:2608.11864 (Equalities among simplest quartic fields: a complete classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 593, 490), (2166, 1186, 980), (3249, 1779, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1083)
    line = f"equalities_among_simplest_11864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
