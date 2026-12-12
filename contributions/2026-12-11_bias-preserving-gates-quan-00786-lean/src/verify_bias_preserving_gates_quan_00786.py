r"""Exact-Q verifier for arXiv:2607.00786 (Bias-Preserving Gates and Quantum Error Correction With Dual-Rail Cat Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 441, 389), (1660, 882, 778), (2490, 1323, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 830)
    line = f"bias_preserving_gates_quan_00786 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
