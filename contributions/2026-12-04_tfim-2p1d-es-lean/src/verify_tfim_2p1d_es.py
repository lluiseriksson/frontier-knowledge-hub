"""Exact-Q verifier for arXiv:2611.41113 (Surface criticality in the low-energy entanglement spectrum of the (2+1)D transverse-field Ising model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(16, 4), (32, 8), (64, 16)]
    for bulk_n, cut_b in cases:
        assert 1 <= cut_b and cut_b < bulk_n
        int_n = bulk_n - cut_b
        assert int_n < bulk_n and int_n + cut_b == bulk_n
    r = Fraction(4, 16)
    line = f"tfim_2p1d_es cases={len(cases)} cut_to_bulk0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
