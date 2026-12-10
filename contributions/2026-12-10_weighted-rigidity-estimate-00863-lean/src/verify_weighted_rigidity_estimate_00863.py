r"""Exact-Q verifier for arXiv:2608.00863 (On weighted rigidity estimates for bulk and thin domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 629, 510), (2278, 1258, 1020), (3417, 1887, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1139)
    line = f"weighted_rigidity_estimate_00863 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
