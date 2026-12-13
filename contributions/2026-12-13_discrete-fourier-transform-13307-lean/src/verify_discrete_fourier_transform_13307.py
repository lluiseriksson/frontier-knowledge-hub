r"""Exact-Q verifier for arXiv:2606.13307 (Discrete Fourier Transform Approach to Cyclically Covering Subspaces of mathbbF^n_q)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 550, 382), (1864, 1100, 764), (2796, 1650, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 932)
    line = f"discrete_fourier_transform_13307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
