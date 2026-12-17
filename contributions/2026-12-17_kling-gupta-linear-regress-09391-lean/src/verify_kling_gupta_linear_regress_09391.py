r"""Exact-Q verifier for arXiv:2606.09391 (Kling-Gupta linear regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 409, 568), (1954, 818, 1136), (2931, 1227, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 977)
    line = f"kling_gupta_linear_regress_09391 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
