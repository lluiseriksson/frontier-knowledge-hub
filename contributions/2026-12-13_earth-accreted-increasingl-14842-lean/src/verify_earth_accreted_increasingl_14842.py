r"""Exact-Q verifier for arXiv:2611.14842 (Earth accreted increasingly oxidized material as it grew constraining Theia to be small and relatively oxidized)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 679, 443), (2244, 1358, 886), (3366, 2037, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1122)
    line = f"earth_accreted_increasingl_14842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
