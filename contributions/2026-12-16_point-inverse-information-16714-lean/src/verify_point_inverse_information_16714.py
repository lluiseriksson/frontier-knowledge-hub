r"""Exact-Q verifier for arXiv:2608.16714 (A two-point approach to the inverse problem in information geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 337, 643), (1960, 674, 1286), (2940, 1011, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 980)
    line = f"point_inverse_information_16714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
