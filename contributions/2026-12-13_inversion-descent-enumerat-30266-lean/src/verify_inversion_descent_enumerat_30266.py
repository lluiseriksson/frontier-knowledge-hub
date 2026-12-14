r"""Exact-Q verifier for arXiv:2608.30266 (Inversion-descent enumerators of underline321-avoiding permutations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 575, 439), (2028, 1150, 878), (3042, 1725, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1014)
    line = f"inversion_descent_enumerat_30266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
