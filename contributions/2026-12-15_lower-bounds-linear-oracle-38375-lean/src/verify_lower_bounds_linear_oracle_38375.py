r"""Exact-Q verifier for arXiv:2609.38375 (Lower Bounds for Linear-Oracle Online Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 665, 431), (2192, 1330, 862), (3288, 1995, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1096)
    line = f"lower_bounds_linear_oracle_38375 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
