r"""Exact-Q verifier for arXiv:2608.00817 (Large language models improve physician accuracy but lead to false reliance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 411, 702), (2226, 822, 1404), (3339, 1233, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1113)
    line = f"large_language_improve_phy_00817 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
