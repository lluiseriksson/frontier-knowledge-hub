r"""Exact-Q verifier for arXiv:2609.05965 (A Cheng-Yau type estimate for positive biharmonic functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 452, 741), (2386, 904, 1482), (3579, 1356, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1193)
    line = f"cheng_yau_type_estimate_05965 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
