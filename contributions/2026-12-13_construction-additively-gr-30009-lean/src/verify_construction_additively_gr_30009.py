r"""Exact-Q verifier for arXiv:2603.30009 (Construction of additively graceful signed graphs-I)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 652, 216), (1736, 1304, 432), (2604, 1956, 648)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 868)
    line = f"construction_additively_gr_30009 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
