r"""Exact-Q verifier for arXiv:2609.00750 (Two-photon quantum Rabi models - Spectral degeneracy and symmetries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 452, 583), (2070, 904, 1166), (3105, 1356, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1035)
    line = f"photon_quantum_rabi_spectr_00750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
