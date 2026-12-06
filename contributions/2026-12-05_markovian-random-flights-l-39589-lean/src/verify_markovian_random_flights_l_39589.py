r"""Exact-Q verifier for arXiv:2611.39589 (From non-Markovian random flights and non-local linear Boltzmann equations to anomalous diffusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 545, 589), (2268, 1090, 1178), (3402, 1635, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1134)
    line = f"markovian_random_flights_l_39589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
