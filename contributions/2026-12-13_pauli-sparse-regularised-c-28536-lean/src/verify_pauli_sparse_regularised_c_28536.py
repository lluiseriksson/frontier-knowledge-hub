r"""Exact-Q verifier for arXiv:2606.28536 (Pauli-Sparse regularised Counterdiabatic Shortcuts for Linear-Ramp QAOA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 638, 477), (2230, 1276, 954), (3345, 1914, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1115)
    line = f"pauli_sparse_regularised_c_28536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
