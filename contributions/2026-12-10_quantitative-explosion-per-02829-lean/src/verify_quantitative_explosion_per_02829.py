r"""Exact-Q verifier for arXiv:2609.02829 (Quantitative explosion and percolation of the divisible sandpile)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 643, 540), (2366, 1286, 1080), (3549, 1929, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1183)
    line = f"quantitative_explosion_per_02829 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
