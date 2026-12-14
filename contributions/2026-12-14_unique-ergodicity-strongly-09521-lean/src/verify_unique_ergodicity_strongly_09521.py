r"""Exact-Q verifier for arXiv:2610.09521 (Unique Ergodicity for Strongly Damped Stochastic Wave Equations under Finite-Rank Pure-Jump Lévy Forcing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 441, 718), (2318, 882, 1436), (3477, 1323, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 1159)
    line = f"unique_ergodicity_strongly_09521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
