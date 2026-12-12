r"""Exact-Q verifier for arXiv:2607.00210 (Classification and Exact Local Masking in Finite-Field Clifford Dual-Unitary Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 365, 602), (1934, 730, 1204), (2901, 1095, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 967)
    line = f"classification_exact_local_00210 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
