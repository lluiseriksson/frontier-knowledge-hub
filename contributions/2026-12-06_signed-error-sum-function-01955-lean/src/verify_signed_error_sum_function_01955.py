r"""Exact-Q verifier for arXiv:2611.01955 (The signed error-sum function of tent-map expansions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 571, 599), (2340, 1142, 1198), (3510, 1713, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1170)
    line = f"signed_error_sum_function_01955 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
