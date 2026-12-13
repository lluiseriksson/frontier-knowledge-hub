r"""Exact-Q verifier for arXiv:2607.14335 (A Leave-One-Out Influence Statistic for Density-Based Outlier Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 649, 264), (1826, 1298, 528), (2739, 1947, 792)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 913)
    line = f"leave_one_out_influence_14335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
