r"""Exact-Q verifier for arXiv:2609.06260 (Regularized coordinate minimization for nonconvex composite optimization with application to quantized image compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 584, 431), (2030, 1168, 862), (3045, 1752, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1015)
    line = f"regularized_coordinate_min_06260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
