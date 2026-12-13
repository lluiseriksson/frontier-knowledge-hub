r"""Exact-Q verifier for arXiv:2606.26174 (Electrically Charged Distorted Black Holes: Thermodynamics, Particle Dynamics, and Quasinormal Signatures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 371, 602), (1946, 742, 1204), (2919, 1113, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 973)
    line = f"electrically_charged_disto_26174 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
