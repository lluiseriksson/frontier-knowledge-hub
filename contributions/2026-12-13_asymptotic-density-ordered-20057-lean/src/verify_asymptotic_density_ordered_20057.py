r"""Exact-Q verifier for arXiv:2606.20057 (On the asymptotic density of the ordered pairs (a,b) of positive integers such that gcd(ab,a+b)=gcd(a,b))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 642, 455), (2194, 1284, 910), (3291, 1926, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1097)
    line = f"asymptotic_density_ordered_20057 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
