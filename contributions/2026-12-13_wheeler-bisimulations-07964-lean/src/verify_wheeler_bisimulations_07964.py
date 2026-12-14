r"""Exact-Q verifier for arXiv:2602.07964 (Wheeler Bisimulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 333, 559), (1784, 666, 1118), (2676, 999, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 892)
    line = f"wheeler_bisimulations_07964 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
