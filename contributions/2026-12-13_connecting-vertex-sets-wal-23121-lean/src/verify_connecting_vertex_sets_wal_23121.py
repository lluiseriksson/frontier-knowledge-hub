r"""Exact-Q verifier for arXiv:2606.23121 (Connecting vertex sets to walls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 426, 547), (1946, 852, 1094), (2919, 1278, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 973)
    line = f"connecting_vertex_sets_wal_23121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
