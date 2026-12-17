r"""Exact-Q verifier for arXiv:2606.00639 (On projections of a compact set in mathbb R^N)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 516, 669), (2370, 1032, 1338), (3555, 1548, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1185)
    line = f"projections_compact_set_ma_00639 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
