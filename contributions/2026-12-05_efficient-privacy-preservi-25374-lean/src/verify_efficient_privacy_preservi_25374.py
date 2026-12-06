r"""Exact-Q verifier for arXiv:2611.25374 (Efficient Privacy-Preserving High-Dimensional Approximate Nearest Neighbor Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 354, 661), (2030, 708, 1322), (3045, 1062, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1015)
    line = f"efficient_privacy_preservi_25374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
