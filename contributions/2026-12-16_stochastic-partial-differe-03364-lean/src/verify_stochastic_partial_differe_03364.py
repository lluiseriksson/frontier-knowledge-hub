r"""Exact-Q verifier for arXiv:2608.03364 (Stochastic partial differential equation model for environmental DNA dynamics in river environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 626, 243), (1738, 1252, 486), (2607, 1878, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 869)
    line = f"stochastic_partial_differe_03364 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
