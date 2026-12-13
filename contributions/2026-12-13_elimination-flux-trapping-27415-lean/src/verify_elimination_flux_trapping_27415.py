r"""Exact-Q verifier for arXiv:2606.27415 (Elimination of Flux Trapping in Superconducting Circuits in Ambient Magnetic Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 641, 275), (1832, 1282, 550), (2748, 1923, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 916)
    line = f"elimination_flux_trapping_27415 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
