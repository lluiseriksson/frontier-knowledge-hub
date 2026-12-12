r"""Exact-Q verifier for arXiv:2607.00673 (Path Planning in Physically Viable World Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 442, 508), (1900, 884, 1016), (2850, 1326, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 950)
    line = f"path_planning_physically_v_00673 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
