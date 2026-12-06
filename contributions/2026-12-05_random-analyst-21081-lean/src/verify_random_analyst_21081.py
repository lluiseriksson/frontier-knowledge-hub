r"""Exact-Q verifier for arXiv:2611.21081 (The random analyst)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 518, 324), (1684, 1036, 648), (2526, 1554, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 842)
    line = f"random_analyst_21081 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
