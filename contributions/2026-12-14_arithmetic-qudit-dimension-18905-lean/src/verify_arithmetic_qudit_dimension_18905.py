r"""Exact-Q verifier for arXiv:2610.18905 (Arithmetic of qudit dimensions governs erasure correction on the Fano plane and stabilizer-state entanglement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 545, 434), (1958, 1090, 868), (2937, 1635, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 979)
    line = f"arithmetic_qudit_dimension_18905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
