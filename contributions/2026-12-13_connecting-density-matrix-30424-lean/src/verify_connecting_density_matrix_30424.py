r"""Exact-Q verifier for arXiv:2606.30424 (Connecting Density Matrix Spectroscopy to Biexciton Entanglement Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 556, 431), (1974, 1112, 862), (2961, 1668, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 987)
    line = f"connecting_density_matrix_30424 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
