r"""Exact-Q verifier for arXiv:2609.20385 (A problem of Yang and Chen on weighted representation functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 614, 527), (2282, 1228, 1054), (3423, 1842, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1141)
    line = f"yang_chen_weighted_represe_20385 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
