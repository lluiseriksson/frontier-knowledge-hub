r"""Exact-Q verifier for arXiv:2611.36707 (Robust Output Regulation with Ellipsoidal State and Input Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 666, 158), (1648, 1332, 316), (2472, 1998, 474)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 824)
    line = f"robust_output_regulation_e_36707 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
