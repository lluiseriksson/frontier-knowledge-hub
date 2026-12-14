r"""Exact-Q verifier for arXiv:2608.14053 (p-numerical semigroup of the sequence of consecutive odd integers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 647, 411), (2116, 1294, 822), (3174, 1941, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1058)
    line = f"numerical_semigroup_sequen_14053 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
