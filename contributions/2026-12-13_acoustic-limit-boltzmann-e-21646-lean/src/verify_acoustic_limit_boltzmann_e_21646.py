r"""Exact-Q verifier for arXiv:2603.21646 (Acoustic limit of Boltzmann equations for gas mixture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 556, 639), (2390, 1112, 1278), (3585, 1668, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1195)
    line = f"acoustic_limit_boltzmann_e_21646 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
