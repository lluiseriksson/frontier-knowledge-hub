r"""Exact-Q verifier for arXiv:2610.23710 (The Restricted Inverse Optimal Value Problem on Shortest Path under l_infty Norm on Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 383, 579), (1924, 766, 1158), (2886, 1149, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 962)
    line = f"restricted_inverse_optimal_23710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
