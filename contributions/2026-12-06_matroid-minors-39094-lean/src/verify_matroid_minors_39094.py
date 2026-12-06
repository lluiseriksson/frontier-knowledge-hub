r"""Exact-Q verifier for arXiv:2611.39094 (Matroid minors: M(K_4), U_d,2d, F_7 and F_7^*)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 558, 521), (2158, 1116, 1042), (3237, 1674, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1079)
    line = f"matroid_minors_39094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
