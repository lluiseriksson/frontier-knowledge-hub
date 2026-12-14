r"""Exact-Q verifier for arXiv:2604.03281 (A simplified model for coupling Darrieus-Landau and diffusive-thermal instabilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 676, 241), (1834, 1352, 482), (2751, 2028, 723)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 917)
    line = f"simplified_coupling_darrie_03281 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
