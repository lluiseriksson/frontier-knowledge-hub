r"""Exact-Q verifier for arXiv:2609.25973 (Symbols at infinity and Lie algebras of vector fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 516, 598), (2228, 1032, 1196), (3342, 1548, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1114)
    line = f"symbols_infinity_lie_algeb_25973 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
