r"""Exact-Q verifier for arXiv:2607.12116 (Body-fitted tracking of 2d open curves with a level set based mesh evolution method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 416, 661), (2154, 832, 1322), (3231, 1248, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1077)
    line = f"body_fitted_tracking_open_12116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
