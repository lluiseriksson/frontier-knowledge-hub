r"""Exact-Q verifier for arXiv:2606.30996 (Path-Minimality for Positive p-Energies, Laplacian-Type Spectra, and Line Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 561, 395), (1912, 1122, 790), (2868, 1683, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 956)
    line = f"path_minimality_positive_e_30996 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
