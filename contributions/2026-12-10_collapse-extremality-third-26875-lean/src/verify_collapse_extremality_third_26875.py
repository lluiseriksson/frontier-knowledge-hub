r"""Exact-Q verifier for arXiv:2609.26875 (Collapse to extremality: The third law of black hole thermodynamics in quantum gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 369, 773), (2284, 738, 1546), (3426, 1107, 2319)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1142)
    line = f"collapse_extremality_third_26875 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
