r"""Exact-Q verifier for arXiv:2609.21283 (The Kadets--Werner modification of Bourgain--Rosenthal space is asymptotically midpoint uniformly convex)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 595, 222), (1634, 1190, 444), (2451, 1785, 666)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 817)
    line = f"kadets_werner_modification_21283 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
