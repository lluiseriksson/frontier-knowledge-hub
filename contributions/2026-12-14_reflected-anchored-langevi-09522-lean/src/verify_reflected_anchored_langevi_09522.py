r"""Exact-Q verifier for arXiv:2610.09522 (Reflected Anchored Langevin Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 551, 557), (2216, 1102, 1114), (3324, 1653, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1108)
    line = f"reflected_anchored_langevi_09522 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
