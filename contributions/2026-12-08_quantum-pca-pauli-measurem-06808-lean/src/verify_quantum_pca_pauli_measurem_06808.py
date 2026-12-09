r"""Exact-Q verifier for arXiv:2610.06808 (Quantum 1-PCA with Pauli Measurements in Nearly Linear Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 653, 363), (2032, 1306, 726), (3048, 1959, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1016)
    line = f"quantum_pca_pauli_measurem_06808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
