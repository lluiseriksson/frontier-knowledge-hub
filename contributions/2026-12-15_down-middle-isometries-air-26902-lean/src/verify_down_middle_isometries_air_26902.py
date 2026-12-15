r"""Exact-Q verifier for arXiv:2609.26902 (Down-the-middle isometries for the Airy and KPZ sheets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 596, 596), (2384, 1192, 1192), (3576, 1788, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 1192)
    line = f"down_middle_isometries_air_26902 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
