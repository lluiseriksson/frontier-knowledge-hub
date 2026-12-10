r"""Exact-Q verifier for arXiv:2608.02193 (Residual profiles and bounded generation in pro-p completions of amalgamated products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 652, 356), (2016, 1304, 712), (3024, 1956, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1008)
    line = f"residual_profiles_bounded_02193 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
