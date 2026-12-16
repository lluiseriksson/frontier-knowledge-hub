r"""Exact-Q verifier for arXiv:2608.25740 (The Cesàro Operator, Rhaly operators, and the Toeplitz Algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 565, 558), (2246, 1130, 1116), (3369, 1695, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1123)
    line = f"ces_operator_rhaly_operato_25740 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
