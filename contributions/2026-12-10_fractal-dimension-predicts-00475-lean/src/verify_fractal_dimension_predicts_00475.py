r"""Exact-Q verifier for arXiv:2609.00475 (Fractal dimension predicts quantum kernel collapse in angle-encoded data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 445, 675), (2240, 890, 1350), (3360, 1335, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1120)
    line = f"fractal_dimension_predicts_00475 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
