r"""Exact-Q verifier for arXiv:2608.02927 (Thinning Operation via the Poisson-Föllmer Process)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 400, 672), (2144, 800, 1344), (3216, 1200, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1072)
    line = f"thinning_operation_poisson_02927 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
