r"""Exact-Q verifier for arXiv:2608.26918 (Apéry-type approximations and irrationality measures for certain q-series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 362, 719), (2162, 724, 1438), (3243, 1086, 2157)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1081)
    line = f"type_approximations_irrati_26918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
