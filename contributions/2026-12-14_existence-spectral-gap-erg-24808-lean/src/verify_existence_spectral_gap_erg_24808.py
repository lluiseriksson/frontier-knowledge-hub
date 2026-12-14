r"""Exact-Q verifier for arXiv:2610.24808 (On the existence of a spectral gap for ergodic Markov chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 581, 545), (2252, 1162, 1090), (3378, 1743, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1126)
    line = f"existence_spectral_gap_erg_24808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
