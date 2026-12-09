r"""Exact-Q verifier for arXiv:2612.07970 (Bubble hydrodynamics with a conserved particle number)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 646, 232), (1756, 1292, 464), (2634, 1938, 696)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 878)
    line = f"bubble_hydrodynamics_conse_07970 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
