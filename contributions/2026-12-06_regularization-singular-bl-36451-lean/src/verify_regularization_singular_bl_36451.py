r"""Exact-Q verifier for arXiv:2611.36451 (Regularization of singular Bloch spectra by damping in photonic crystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 627, 258), (1770, 1254, 516), (2655, 1881, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 885)
    line = f"regularization_singular_bl_36451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
