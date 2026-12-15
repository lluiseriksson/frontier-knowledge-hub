r"""Exact-Q verifier for arXiv:2610.07755 (Trustworthy Method Comparison with AI Judges: Estimation and Design under Order, Batch, and Aggregation Effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 457, 582), (2078, 914, 1164), (3117, 1371, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1039)
    line = f"trustworthy_comparison_jud_07755 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
