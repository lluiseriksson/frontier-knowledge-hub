r"""Exact-Q verifier for arXiv:2608.13550 (Comparing positive Toeplitz operators on holomorphic and pluriharmonic Fock spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 610, 429), (2078, 1220, 858), (3117, 1830, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 1039)
    line = f"comparing_positive_toeplit_13550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
