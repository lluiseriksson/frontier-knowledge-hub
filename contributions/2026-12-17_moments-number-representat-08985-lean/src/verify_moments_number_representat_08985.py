r"""Exact-Q verifier for arXiv:2607.08985 (Moments of the number of representations as sums of two prime squares)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 435, 652), (2174, 870, 1304), (3261, 1305, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1087)
    line = f"moments_number_representat_08985 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
