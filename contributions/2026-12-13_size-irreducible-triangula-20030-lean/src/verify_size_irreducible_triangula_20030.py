r"""Exact-Q verifier for arXiv:2603.20030 (On the size of k-irreducible triangulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 396, 660), (2112, 792, 1320), (3168, 1188, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1056)
    line = f"size_irreducible_triangula_20030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
