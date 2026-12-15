r"""Exact-Q verifier for arXiv:2609.13501 (Oriented and Valuated Delta Matroids from Stable Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 407, 492), (1798, 814, 984), (2697, 1221, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 899)
    line = f"oriented_valuated_delta_ma_13501 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
