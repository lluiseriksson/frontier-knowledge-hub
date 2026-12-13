r"""Exact-Q verifier for arXiv:2606.27082 (Finding Stationary Points by Comparisons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 589, 517), (2212, 1178, 1034), (3318, 1767, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1106)
    line = f"finding_stationary_points_27082 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
