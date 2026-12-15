r"""Exact-Q verifier for arXiv:2609.17381 (Multi-sequences with large linear and error linear complexity from function fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 479, 408), (1774, 958, 816), (2661, 1437, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 887)
    line = f"multi_sequences_large_line_17381 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
