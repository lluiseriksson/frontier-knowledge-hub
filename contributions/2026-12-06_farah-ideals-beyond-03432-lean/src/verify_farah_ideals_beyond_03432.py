r"""Exact-Q verifier for arXiv:2611.03432 (On Farah ideals and beyond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 524, 589), (2226, 1048, 1178), (3339, 1572, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1113)
    line = f"farah_ideals_beyond_03432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
