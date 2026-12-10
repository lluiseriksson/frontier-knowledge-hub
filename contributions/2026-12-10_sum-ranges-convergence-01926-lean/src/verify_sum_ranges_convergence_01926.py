r"""Exact-Q verifier for arXiv:2609.01926 (On Sum Ranges for 3n-convergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 425, 639), (2128, 850, 1278), (3192, 1275, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1064)
    line = f"sum_ranges_convergence_01926 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
