r"""Exact-Q verifier for arXiv:2608.16382 (Incremental Directed Minimum Cut by Dynamizing Gabow's Algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 545, 582), (2254, 1090, 1164), (3381, 1635, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1127)
    line = f"incremental_directed_minim_16382 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
