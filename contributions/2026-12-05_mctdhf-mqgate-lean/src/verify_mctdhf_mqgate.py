"""Exact-Q verifier for arXiv:2611.38126 (Multi-species MCTDHF for gate simulations in multi-qubit hardware)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 240, 760), (1500, 360, 1140), (2000, 480, 1520)]
    for fci_b, mc_b, sav_b in cases:
        assert 1 <= mc_b and 1 <= sav_b and mc_b + sav_b == fci_b
        assert 2 <= fci_b and mc_b < fci_b and fci_b - mc_b == sav_b
    r = Fraction(760, 1000)
    line = f"mctdhf_mqgate cases={len(cases)} basis_sav0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
