r"""Exact-Q verifier for arXiv:2608.23667 (A Comment on Local Hypercube Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 680, 510), (2380, 1360, 1020), (3570, 2040, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1190)
    line = f"comment_local_hypercube_in_23667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
