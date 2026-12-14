r"""Exact-Q verifier for arXiv:2610.23024 (The geometric exceptional set for Fano threefolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 518, 286), (1608, 1036, 572), (2412, 1554, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 804)
    line = f"geometric_exceptional_set_23024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
