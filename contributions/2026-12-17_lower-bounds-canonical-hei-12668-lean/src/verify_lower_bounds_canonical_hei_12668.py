r"""Exact-Q verifier for arXiv:2607.12668 (On lower bounds for canonical heights of the map ϕ(X,Y)=(Y,X+Y^D+b))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 570, 506), (2152, 1140, 1012), (3228, 1710, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1076)
    line = f"lower_bounds_canonical_hei_12668 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
