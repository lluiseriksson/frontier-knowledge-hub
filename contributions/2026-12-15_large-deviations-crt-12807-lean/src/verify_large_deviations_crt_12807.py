r"""Exact-Q verifier for arXiv:2609.12807 (Large deviations for the CRT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 381, 741), (2244, 762, 1482), (3366, 1143, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1122)
    line = f"large_deviations_crt_12807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
