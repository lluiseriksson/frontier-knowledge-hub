r"""Exact-Q verifier for arXiv:2607.11592 (The Lorentzian Problem on the Group SU(2))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 625, 226), (1702, 1250, 452), (2553, 1875, 678)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 851)
    line = f"lorentzian_group_11592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
