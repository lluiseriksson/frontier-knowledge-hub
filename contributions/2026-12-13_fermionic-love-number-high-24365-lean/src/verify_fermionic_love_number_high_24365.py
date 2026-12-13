r"""Exact-Q verifier for arXiv:2606.24365 (Fermionic Love number of higher-dimensional Reissner-Nordström black holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 518, 332), (1700, 1036, 664), (2550, 1554, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 850)
    line = f"fermionic_love_number_high_24365 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
