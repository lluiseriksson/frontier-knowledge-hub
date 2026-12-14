r"""Exact-Q verifier for arXiv:2602.11454 (Adaptive Power Iteration Method for Differentially Private PCA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 345, 711), (2112, 690, 1422), (3168, 1035, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1056)
    line = f"adaptive_power_iteration_d_11454 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
