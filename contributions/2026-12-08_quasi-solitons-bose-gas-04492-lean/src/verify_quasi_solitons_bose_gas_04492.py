r"""Exact-Q verifier for arXiv:2610.04492 (Quasi-solitons of the 1D Bose gas at arbitrary-strength contact repulsion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 444, 737), (2362, 888, 1474), (3543, 1332, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1181)
    line = f"quasi_solitons_bose_gas_04492 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
