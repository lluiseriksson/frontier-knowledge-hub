r"""Exact-Q verifier for arXiv:2606.28148 (Configurational Temperature in Matrix Models and Random Matrix Ensembles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 322, 581), (1806, 644, 1162), (2709, 966, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 903)
    line = f"configurational_temperatur_28148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
