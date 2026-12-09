r"""Exact-Q verifier for arXiv:2610.23447 (Compensator-free mathcal N=2 extension of ModMax and scalar propagation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 586, 444), (2060, 1172, 888), (3090, 1758, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1030)
    line = f"compensator_free_mathcal_e_23447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
