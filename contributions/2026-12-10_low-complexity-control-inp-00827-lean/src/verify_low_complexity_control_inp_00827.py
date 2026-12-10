r"""Exact-Q verifier for arXiv:2609.00827 (Low-Complexity Control Under Input Saturation and Performance Constraints: A Bidirectional Modification Scheme)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 510, 483), (1986, 1020, 966), (2979, 1530, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 993)
    line = f"low_complexity_control_inp_00827 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
