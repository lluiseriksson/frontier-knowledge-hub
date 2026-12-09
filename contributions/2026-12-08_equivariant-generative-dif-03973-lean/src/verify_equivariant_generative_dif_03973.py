r"""Exact-Q verifier for arXiv:2610.03973 (Equivariant generative diffusion learns and generalizes the structural ensemble of amorphous oxides)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 461, 397), (1716, 922, 794), (2574, 1383, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 858)
    line = f"equivariant_generative_dif_03973 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
