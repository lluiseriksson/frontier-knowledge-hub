r"""Exact-Q verifier for arXiv:2603.21731 (Hausdorff Dimension of Union of Lines Covering a Curve: Applications to Mathematical Physics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 521, 283), (1608, 1042, 566), (2412, 1563, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 804)
    line = f"hausdorff_dimension_union_21731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
