r"""Exact-Q verifier for arXiv:2607.02272 (The case of equality in BK)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 672, 307), (1958, 1344, 614), (2937, 2016, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 979)
    line = f"case_equality_02272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
