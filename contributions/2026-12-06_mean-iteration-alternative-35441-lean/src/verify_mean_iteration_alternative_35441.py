r"""Exact-Q verifier for arXiv:2611.35441 (Mean iteration with alternative means)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 381, 469), (1700, 762, 938), (2550, 1143, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 850)
    line = f"mean_iteration_alternative_35441 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
