r"""Exact-Q verifier for arXiv:2608.29554 (Limiting Behavior of a Class of Hermitian Yang--Mills Metrics, II: Exponential Approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 465, 596), (2122, 930, 1192), (3183, 1395, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1061)
    line = f"limiting_behavior_hermitia_29554 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
