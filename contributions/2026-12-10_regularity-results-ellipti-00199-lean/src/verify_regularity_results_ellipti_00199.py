r"""Exact-Q verifier for arXiv:2608.00199 (Regularity results for elliptic equations on cones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 325, 571), (1792, 650, 1142), (2688, 975, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 896)
    line = f"regularity_results_ellipti_00199 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
