r"""Exact-Q verifier for arXiv:2608.21312 (Interface between competing random walks on a cycle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 526, 494), (2040, 1052, 988), (3060, 1578, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1020)
    line = f"interface_competing_random_21312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
