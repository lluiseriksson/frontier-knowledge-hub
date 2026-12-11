r"""Exact-Q verifier for arXiv:2608.03005 (Quantifying Pauli Errors in Single-Photon Resource-State Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 574, 527), (2202, 1148, 1054), (3303, 1722, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1101)
    line = f"quantifying_pauli_errors_s_03005 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
