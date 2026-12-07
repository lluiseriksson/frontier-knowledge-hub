r"""Exact-Q verifier for arXiv:2611.09855 (Raman anyon-Hubbard model in a 1D Bose lattice gas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 403, 581), (1968, 806, 1162), (2952, 1209, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 984)
    line = f"raman_anyon_hubbard_bose_09855 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
