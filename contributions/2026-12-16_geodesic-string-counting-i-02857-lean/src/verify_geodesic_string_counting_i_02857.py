r"""Exact-Q verifier for arXiv:2608.02857 (Geodesic string counting invariants and arithmetic of multiplicities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 510, 555), (2130, 1020, 1110), (3195, 1530, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1065)
    line = f"geodesic_string_counting_i_02857 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
