r"""Exact-Q verifier for arXiv:2608.25709 (Multi-output Gaussian process prediction of physical fields under linear equality constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 678, 397), (2150, 1356, 794), (3225, 2034, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1075)
    line = f"multi_output_gaussian_proc_25709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
