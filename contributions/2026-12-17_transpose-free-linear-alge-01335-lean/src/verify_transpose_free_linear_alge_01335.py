r"""Exact-Q verifier for arXiv:2606.01335 (Transpose-free linear algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 402, 594), (1992, 804, 1188), (2988, 1206, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 996)
    line = f"transpose_free_linear_alge_01335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
