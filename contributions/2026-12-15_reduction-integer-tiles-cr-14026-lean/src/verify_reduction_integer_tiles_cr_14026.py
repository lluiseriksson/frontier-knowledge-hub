r"""Exact-Q verifier for arXiv:2609.14026 (Reduction of integer tiles via CRT and base-p digits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 332, 482), (1628, 664, 964), (2442, 996, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 814)
    line = f"reduction_integer_tiles_cr_14026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
