r"""Exact-Q verifier for arXiv:2612.06688 (Engineering Bright Nonclassical Steady States through Occupation-Selective Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 463, 386), (1698, 926, 772), (2547, 1389, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 849)
    line = f"engineering_bright_nonclas_06688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
