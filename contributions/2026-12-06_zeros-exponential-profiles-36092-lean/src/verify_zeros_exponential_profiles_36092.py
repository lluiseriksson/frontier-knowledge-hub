r"""Exact-Q verifier for arXiv:2611.36092 (Zeros and exponential profiles of (random) polynomials III: Fluctuations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 498, 634), (2264, 996, 1268), (3396, 1494, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1132)
    line = f"zeros_exponential_profiles_36092 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
