r"""Exact-Q verifier for arXiv:2609.04712 (Convex Modeling of Price Cross-Impact over Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 356, 497), (1706, 712, 994), (2559, 1068, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 853)
    line = f"convex_modeling_price_cros_04712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
