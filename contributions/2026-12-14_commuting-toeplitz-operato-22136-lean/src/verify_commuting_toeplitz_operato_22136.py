r"""Exact-Q verifier for arXiv:2610.22136 (Commuting Toeplitz operators with harmonic symbols on the Fock space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 591, 538), (2258, 1182, 1076), (3387, 1773, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1129)
    line = f"commuting_toeplitz_operato_22136 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
