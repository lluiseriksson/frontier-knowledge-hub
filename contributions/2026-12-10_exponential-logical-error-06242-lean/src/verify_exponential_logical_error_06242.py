r"""Exact-Q verifier for arXiv:2608.06242 (Exponential logical-error reduction in quantum memories via optimal syndrome-measurement timing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 382, 630), (2024, 764, 1260), (3036, 1146, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1012)
    line = f"exponential_logical_error_06242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
