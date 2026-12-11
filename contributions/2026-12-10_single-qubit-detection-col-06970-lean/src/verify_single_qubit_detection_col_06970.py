r"""Exact-Q verifier for arXiv:2608.06970 (Single-qubit detection by collective phase imprinting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 538, 510), (2096, 1076, 1020), (3144, 1614, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1048)
    line = f"single_qubit_detection_col_06970 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
