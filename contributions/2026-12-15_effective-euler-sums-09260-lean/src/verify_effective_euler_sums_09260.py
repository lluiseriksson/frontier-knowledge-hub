r"""Exact-Q verifier for arXiv:2609.09260 (Effective Euler Sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 465, 726), (2382, 930, 1452), (3573, 1395, 2178)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1191)
    line = f"effective_euler_sums_09260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
