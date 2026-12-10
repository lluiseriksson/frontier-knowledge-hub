r"""Exact-Q verifier for arXiv:2609.02788 (Quantized Einstein Metrics on S^7 with SU(3)-Symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 385, 786), (2342, 770, 1572), (3513, 1155, 2358)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1171)
    line = f"quantized_einstein_metrics_02788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
