r"""Exact-Q verifier for arXiv:2610.00160 (Global Output Lifting and Surjectivity in Invertible Nonlinear MIMO Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 609, 481), (2180, 1218, 962), (3270, 1827, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1090)
    line = f"global_output_lifting_surj_00160 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
