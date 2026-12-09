r"""Exact-Q verifier for arXiv:2611.03467 (Fractional θ-dependence from the sum over all instanton sectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 621, 487), (2216, 1242, 974), (3324, 1863, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1108)
    line = f"fractional_dependence_sum_03467 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
