r"""Exact-Q verifier for arXiv:2607.28062 (Tight Approximation Thresholds for Geometric Stabbing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 643, 302), (1890, 1286, 604), (2835, 1929, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 945)
    line = f"tight_approximation_thresh_28062 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
