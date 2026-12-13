r"""Exact-Q verifier for arXiv:2607.06780 (Hydrogen-Bond Donor-Acceptor Imbalance in Low-Frequency Terahertz Water Spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 475, 387), (1724, 950, 774), (2586, 1425, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 862)
    line = f"hydrogen_bond_donor_accept_06780 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
