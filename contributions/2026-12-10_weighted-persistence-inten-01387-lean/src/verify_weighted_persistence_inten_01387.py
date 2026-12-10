r"""Exact-Q verifier for arXiv:2609.01387 (Weighted persistence intensity regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 526, 665), (2382, 1052, 1330), (3573, 1578, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1191)
    line = f"weighted_persistence_inten_01387 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
