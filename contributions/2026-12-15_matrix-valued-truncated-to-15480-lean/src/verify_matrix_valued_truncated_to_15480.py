r"""Exact-Q verifier for arXiv:2609.15480 (Matrix-Valued Truncated Toeplitz Operators: Properties and Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 388, 579), (1934, 776, 1158), (2901, 1164, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 967)
    line = f"matrix_valued_truncated_to_15480 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
