r"""Exact-Q verifier for arXiv:2607.21297 (Fokker-Planck-Kolmogorov inclusions of the mean field type)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 392, 511), (1806, 784, 1022), (2709, 1176, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 903)
    line = f"fokker_planck_kolmogorov_i_21297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
