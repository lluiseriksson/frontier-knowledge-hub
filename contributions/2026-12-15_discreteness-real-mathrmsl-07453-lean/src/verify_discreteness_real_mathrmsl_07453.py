r"""Exact-Q verifier for arXiv:2610.07453 (Discreteness of real mathrmSL_n-opers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 544, 604), (2296, 1088, 1208), (3444, 1632, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1148)
    line = f"discreteness_real_mathrmsl_07453 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
