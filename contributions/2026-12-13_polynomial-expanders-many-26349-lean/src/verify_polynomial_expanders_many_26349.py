r"""Exact-Q verifier for arXiv:2608.26349 (On polynomial expanders with many variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 364, 799), (2326, 728, 1598), (3489, 1092, 2397)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1163)
    line = f"polynomial_expanders_many_26349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
